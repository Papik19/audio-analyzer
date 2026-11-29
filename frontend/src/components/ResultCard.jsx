import { formatDate, formatDuration, formatKeyWithFit } from "../format";
import AudioSection from "./AudioSection";
import ExportButtons from "./ExportButtons";
import FeatureHelp from "./FeatureHelp";

function ResultCard({ result }) {
  const rows = [
    ["Czas trwania", formatDuration(result.durationSeconds)],
    ["Częstotliwość próbkowania", `${result.sampleRate} Hz`, "sampleRate"],
    ["Tempo", `${result.tempoBpm} BPM`, "tempo"],
    ["Tonacja", formatKeyWithFit(result.key, result.keyMode, result.keyConfidence), "key"],
    ["Głośność (średnia, RMS)", `${result.loudnessDb} dB`, "loudness"],
    ["Centroid spektralny", `${result.spectralCentroidHz} Hz`, "centroid"],
    ["Rolloff spektralny", `${result.spectralRolloffHz} Hz`, "rolloff"],
    ["Zero-crossing rate", result.zeroCrossingRate, "zcr"],
    ["Czas analizy", `${result.processingTimeSeconds} s`],
  ];

  return (
    <section className="card">
      <h2>Wyniki analizy</h2>
      <p className="muted">
        {result.fileName} · {formatDate(result.createdAt)}
      </p>

      <ExportButtons
        items={[result]}
        fileName={`analiza-${result.id}`}
        label="Eksportuj wyniki:"
      />

      {result.hasAudio ? (
        <AudioSection
          key={result.id}
          analysisId={result.id}
          duration={result.durationSeconds}
        />
      ) : (
        <p className="muted">Brak zapisanego pliku audio dla tej analizy.</p>
      )}

      <table className="results-table">
        <tbody>
          {rows.map(([label, value, help]) => (
            <tr key={label}>
              <th>
                {label}
                {help && <FeatureHelp id={help} />}
              </th>
              <td>{value}</td>
            </tr>
          ))}
        </tbody>
      </table>
      <h3>
        Współczynniki MFCC (średnie)
        <FeatureHelp id="mfcc" />
      </h3>
      <p className="mfcc">{result.mfccMean.join(", ")}</p>
    </section>
  );
}

export default ResultCard;