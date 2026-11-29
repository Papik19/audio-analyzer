export function formatDuration(totalSeconds) {
  const total = Math.round(totalSeconds);
  const minutes = Math.floor(total / 60);
  const seconds = String(total % 60).padStart(2, "0");
  return `${minutes}:${seconds}`;
}

export function formatDate(value) {
  if (!value) {
    return "";
  }

  const hasTimeZone = /(Z|[+-]\d{2}:\d{2})$/.test(value);
  const date = new Date(hasTimeZone ? value : `${value}Z`);
  return date.toLocaleString("pl-PL");
}

export function formatSigned(value, digits = 2) {
  const rounded = Number(value.toFixed(digits));
  if (rounded === 0) {
    return "0";
  }
  return `${rounded > 0 ? "+" : ""}${rounded}`;
}

export function formatPercent(from, to) {
  if (!from) {
    return "–";
  }

  const rounded = Number((((to - from) / Math.abs(from)) * 100).toFixed(1));
  if (rounded === 0) {
    return "0%";
  }
  return `${rounded > 0 ? "+" : ""}${rounded}%`;
}

const KEY_MODE_NAMES = { major: "dur", minor: "moll" };

export function formatKey(key, mode) {
  const modeName = KEY_MODE_NAMES[mode];
  if (!key || !modeName) {
    return "–";
  }
  return `${key}-${modeName}`;
}

export function formatKeyWithFit(key, mode, confidence) {
  const label = formatKey(key, mode);
  if (label === "–" || confidence === null || confidence === undefined) {
    return label;
  }
  return `${label} (dopasowanie ${Math.round(confidence * 100)}%)`;
}