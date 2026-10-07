import { useEffect, useState } from "react";

import { fetchVocab } from "../api/client.ts";

const COLOUR_CLASS: Record<string, string> = {
  done: "bg-badge-done/15 text-badge-done",
  progress: "bg-badge-progress/15 text-badge-progress",
  draft: "bg-badge-draft/15 text-badge-draft",
  blocked: "bg-badge-blocked/15 text-badge-blocked",
  review: "bg-badge-review/15 text-badge-review",
  ready: "bg-badge-ready/15 text-badge-ready",
  planned: "bg-badge-planned/15 text-badge-planned",
  inbox: "bg-badge-inbox/15 text-badge-inbox",
};

const DEFAULT_CLASS = "bg-badge-default/15 text-badge-default";

interface StatusBadgeProps {
  status?: string | null;
}

export function StatusBadge({ status }: StatusBadgeProps): React.JSX.Element {
  const trimmed = status?.trim() || "Unknown";
  const [token, setToken] = useState<string | null>(null);

  useEffect(() => {
    let live = true;
    fetchVocab()
      .then((vocab) => {
        if (live) setToken(vocab.colours[trimmed] ?? null);
      })
      .catch(() => {
        if (live) setToken(null);
      });
    return () => {
      live = false;
    };
  }, [trimmed]);

  const colourClass = (token && COLOUR_CLASS[token]) || DEFAULT_CLASS;

  return (
    <span
      className={`inline-flex items-center rounded-full px-2 py-0.5 font-mono text-xs font-medium ${colourClass}`}
    >
      {trimmed}
    </span>
  );
}
