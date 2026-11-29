import io
import os
import tempfile
import time

import librosa
import librosa.display
import numpy as np
from fastapi import FastAPI, File, HTTPException, Query, UploadFile
from fastapi.responses import Response
from matplotlib.figure import Figure

app = FastAPI(title="Audio Analysis Service")

ALLOWED_EXTENSIONS = {".wav", ".mp3", ".flac", ".ogg"}
SAMPLE_RATE = 22050
SPECTROGRAM_KINDS = {"mel", "linear"}
TIMELINE_MAX_POINTS = 600

# Nazwy dźwięków w kolejności chromatycznej, zaczynając od C.
PITCH_CLASSES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]

# Profile tonacji Krumhansla-Kesslera (intensywność dźwięków skali względem toniki).
MAJOR_PROFILE = np.array(
    [6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88]
)
MINOR_PROFILE = np.array(
    [6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17]
)


def load_audio(file: UploadFile):
    extension = os.path.splitext(file.filename or "")[1].lower()
    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail=f"Nieobsługiwany format pliku: '{extension}'. "
                   f"Dozwolone formaty: {', '.join(sorted(ALLOWED_EXTENSIONS))}",
        )

    with tempfile.TemporaryDirectory() as temp_dir:
        path = os.path.join(temp_dir, "audio" + extension)
        with open(path, "wb") as saved_file:
            saved_file.write(file.file.read())

        try:
            y, sr = librosa.load(path, sr=SAMPLE_RATE, mono=True)
        except Exception as error:
            raise HTTPException(
                status_code=422,
                detail=f"Nie udało się wczytać pliku audio: {error}",
            )

    if len(y) == 0:
        raise HTTPException(status_code=422, detail="Plik audio jest pusty.")

    return y, sr


def downsample(values, max_points):
    values = np.asarray(values)
    if len(values) <= max_points:
        return values
    chunks = np.array_split(values, max_points)
    return np.array([chunk.mean() for chunk in chunks])


def detect_key(y, sr):
    """Wyznacza tonację metodą Krumhansla-Schmuckler.

    Uśredniony w czasie chromagram (energia 12 klas wysokości dźwięku) jest
    porównywany ze wszystkimi 24 profilami tonacji (12 durowych i 12 molowych).
    Wygrywa tonacja o największym współczynniku korelacji Pearsona.

    Zwraca (tonika, tryb, korelacja) albo (None, None, 0.0), gdy nagranie
    nie zawiera dźwięków o określonej wysokości (np. cisza).
    """
    if np.max(np.abs(y)) < 1e-4:
        return None, None, 0.0

    chroma = librosa.feature.chroma_cqt(y=y, sr=sr, hop_length=2048)
    chroma_mean = np.mean(chroma, axis=1)

    if np.std(chroma_mean) < 1e-6:
        return None, None, 0.0

    best_corr = -2.0
    best_tonic = 0
    best_mode = "major"

    for mode, profile in (("major", MAJOR_PROFILE), ("minor", MINOR_PROFILE)):
        for shift in range(12):
            corr = float(np.corrcoef(chroma_mean, np.roll(profile, shift))[0, 1])
            if corr > best_corr:
                best_corr = corr
                best_tonic = shift
                best_mode = mode

    return PITCH_CLASSES[best_tonic], best_mode, max(0.0, best_corr)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/analyze")
def analyze(file: UploadFile = File(...)):
    started = time.perf_counter()
    y, sr = load_audio(file)

    duration = librosa.get_duration(y=y, sr=sr)
    tempo, _ = librosa.beat.beat_track(y=y, sr=sr)
    rms = librosa.feature.rms(y=y)[0]
    centroid = librosa.feature.spectral_centroid(y=y, sr=sr)[0]
    rolloff = librosa.feature.spectral_rolloff(y=y, sr=sr)[0]
    zcr = librosa.feature.zero_crossing_rate(y)[0]
    mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13)
    key, key_mode, key_confidence = detect_key(y, sr)

    rms_mean = float(np.mean(rms))
    loudness_db = 20 * np.log10(rms_mean + 1e-10)

    return {
        "file_name": file.filename,
        "duration_seconds": round(float(duration), 2),
        "sample_rate": int(sr),
        "tempo_bpm": round(float(np.atleast_1d(tempo)[0]), 1),
        "key": key,
        "key_mode": key_mode,
        "key_confidence": round(key_confidence, 3),
        "rms_mean": round(rms_mean, 4),
        "loudness_db": round(float(loudness_db), 2),
        "spectral_centroid_hz": round(float(np.mean(centroid)), 1),
        "spectral_rolloff_hz": round(float(np.mean(rolloff)), 1),
        "zero_crossing_rate": round(float(np.mean(zcr)), 4),
        "mfcc_mean": [round(float(v), 2) for v in np.mean(mfcc, axis=1)],
        "processing_time_seconds": round(time.perf_counter() - started, 2),
    }


@app.post("/timeline")
def timeline(file: UploadFile = File(...)):
    y, sr = load_audio(file)
    hop_length = 512

    rms = librosa.feature.rms(y=y, hop_length=hop_length)[0]
    centroid = librosa.feature.spectral_centroid(y=y, sr=sr, hop_length=hop_length)[0]
    frames = min(len(rms), len(centroid))
    rms = rms[:frames]
    centroid = centroid[:frames]
    times = librosa.times_like(rms, sr=sr, hop_length=hop_length)

    _, beat_frames = librosa.beat.beat_track(y=y, sr=sr, hop_length=hop_length)
    beat_times = librosa.frames_to_time(beat_frames, sr=sr, hop_length=hop_length)

    times_small = downsample(times, TIMELINE_MAX_POINTS)
    rms_small = downsample(rms, TIMELINE_MAX_POINTS)
    centroid_small = downsample(centroid, TIMELINE_MAX_POINTS)
    rms_db = 20 * np.log10(np.maximum(rms_small, 1e-5))

    return {
        "beats": [round(float(t), 3) for t in beat_times],
        "times": [round(float(t), 2) for t in times_small],
        "rms_db": [round(float(v), 1) for v in rms_db],
        "centroid_hz": [round(float(v), 1) for v in centroid_small],
    }


@app.post("/spectrogram")
def spectrogram(file: UploadFile = File(...), kind: str = Query("mel")):
    if kind not in SPECTROGRAM_KINDS:
        raise HTTPException(
            status_code=400,
            detail="Nieprawidłowy typ spektrogramu. Dozwolone: mel, linear.",
        )

    y, sr = load_audio(file)
    hop_length = 512

    figure = Figure(figsize=(10, 4), dpi=100)
    ax = figure.subplots()

    if kind == "mel":
        mel = librosa.feature.melspectrogram(
            y=y, sr=sr, n_fft=2048, hop_length=hop_length, n_mels=128
        )
        data_db = librosa.power_to_db(mel, ref=np.max)
        image = librosa.display.specshow(
            data_db, sr=sr, hop_length=hop_length, x_axis="time", y_axis="mel", ax=ax
        )
        ax.set_title("Melspektrogram")
        ax.set_ylabel("Częstotliwość [Hz, skala mel]")
    else:
        stft = librosa.stft(y, n_fft=2048, hop_length=hop_length)
        data_db = librosa.amplitude_to_db(np.abs(stft), ref=np.max)
        image = librosa.display.specshow(
            data_db, sr=sr, hop_length=hop_length, x_axis="time", y_axis="hz", ax=ax
        )
        ax.set_title("Spektrogram liniowy")
        ax.set_ylabel("Częstotliwość [Hz]")

    ax.set_xlabel("Czas [s]")
    figure.colorbar(image, ax=ax, format="%+2.0f dB")

    buffer = io.BytesIO()
    figure.savefig(buffer, format="png", bbox_inches="tight")

    return Response(content=buffer.getvalue(), media_type="image/png")