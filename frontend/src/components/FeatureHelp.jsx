import { useId, useState } from "react";
import { GLOSSARY } from "../glossary";
import "./FeatureHelp.css";

function FeatureHelp({ id }) {
  const [open, setOpen] = useState(false);
  const panelId = useId();
  const entry = GLOSSARY[id];

  if (!entry) {
    return null;
  }

  return (
    <span className="feature-help">
      <button
        type="button"
        className="feature-help-button"
        aria-expanded={open}
        aria-controls={panelId}
        aria-label={`Co oznacza: ${entry.title}?`}
        title="Co to oznacza?"
        onClick={() => setOpen((value) => !value)}
      >
        ?
      </button>
      {open && (
        <span id={panelId} className="feature-help-text" role="note">
          {entry.text}
        </span>
      )}
    </span>
  );
}

export default FeatureHelp;