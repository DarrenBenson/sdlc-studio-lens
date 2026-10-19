import { glossary } from "../lib/glossary.ts";

/** A metric name that opens its glossary entry. */
export function MetricLabel({ name }: { name: string }) {
  const entry = glossary[name];
  if (!entry) {
    return <span>{name}</span>;
  }
  return (
    <details className="inline">
      <summary className="inline cursor-pointer">{name}</summary>
      <span className="block">{entry}</span>
    </details>
  );
}
