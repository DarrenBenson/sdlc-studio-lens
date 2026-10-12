import { useEffect, useMemo, useState } from "react";
import Markdown, { type Components } from "react-markdown";
import { Link, useLocation, useParams } from "react-router";
import rehypeHighlight from "rehype-highlight";
import remarkGfm from "remark-gfm";

import {
  fetchAllDocuments,
  fetchDocument,
  fetchRelatedDocuments,
} from "../api/client.ts";
import { DocumentMetaCard } from "../components/DocumentMetaCard.tsx";
import { StatusBadge } from "../components/StatusBadge.tsx";
import { TypeBadge } from "../components/TypeBadge.tsx";
import { idHead } from "../lib/buildTree.ts";
import { extractMetadataHeader } from "../lib/docMetadata.ts";
import {
  buildRefMap,
  rehypeIdLinks,
  resolveRef,
  type IdTarget,
} from "../lib/idLinkPlugin.ts";
import type {
  DocumentDetail,
  DocumentListItem,
  DocumentRelationships,
  RelatedDocumentItem,
} from "../types/index.ts";

// Known v3 metadata header fields promoted to friendly labelled rows. Any key
// listed here is rendered explicitly and excluded from the generic table below
// so it is not shown twice.
const PROMOTED_METADATA: readonly (readonly [string, string])[] = [
  ["raised-by", "Raised by"],
  ["verification_depth", "Verification depth"],
  ["triaged-by", "Triaged by"],
  ["consolidation", "Consolidation"],
  ["created-by", "Created by"],
  ["size", "Size"],
  ["affects", "Affects"],
  ["estimated-by", "Estimated-by"],
  ["delivered-by", "Delivered-by"],
];

const PROMOTED_KEYS = new Set(PROMOTED_METADATA.map(([key]) => key));

function RelatedDocLink({
  item,
  slug,
  fromTree,
}: {
  item: RelatedDocumentItem;
  slug: string;
  fromTree?: boolean;
}): React.JSX.Element {
  return (
    <Link
      to={`/projects/${slug}/documents/${item.type}/${item.doc_id}`}
      state={fromTree ? { from: "tree" } : undefined}
      className="flex items-center gap-2 rounded px-2 py-1.5 text-sm hover:bg-bg-elevated"
    >
      <TypeBadge type={item.type} />
      <span className="min-w-0 flex-1 truncate text-text-primary">
        {item.title}
      </span>
      {item.status && <StatusBadge status={item.status} />}
    </Link>
  );
}

export function DocumentView(): React.JSX.Element {
  const { slug, type, docId } = useParams<{
    slug: string;
    type: string;
    docId: string;
  }>();

  const location = useLocation();
  const fromTree = (location.state as { from?: string } | null)?.from === "tree";

  const [doc, setDoc] = useState<DocumentDetail | null>(null);
  const [related, setRelated] = useState<DocumentRelationships | null>(null);
  const [siblings, setSiblings] = useState<DocumentListItem[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (!slug || !type || !docId) return;
    setLoading(true);
    setError(null);
    setRelated(null);

    Promise.all([
      fetchDocument(slug, type, docId),
      fetchRelatedDocuments(slug, type, docId).catch(() => null),
    ])
      .then(([docData, relData]) => {
        setDoc(docData);
        setRelated(relData);
      })
      .catch((err: unknown) => {
        setError(err instanceof Error ? err.message : "Unknown error");
      })
      .finally(() => setLoading(false));
  }, [slug, type, docId]);

  // Load the project's documents to resolve inline id references to real routes.
  // Best-effort: an empty list simply leaves ids as plain text.
  useEffect(() => {
    if (!slug) return;
    let active = true;
    Promise.resolve(fetchAllDocuments(slug))
      .then((docs) => {
        if (active) setSiblings(docs ?? []);
      })
      .catch(() => {
        if (active) setSiblings([]);
      });
    return () => {
      active = false;
    };
  }, [slug]);

  const refMap = useMemo(() => buildRefMap(siblings), [siblings]);

  // Split the leading blockquote metadata out of the body once per document.
  const parsed = useMemo(
    () => extractMetadataHeader(doc?.content ?? ""),
    [doc?.content],
  );

  const markdownComponents = useMemo<Components>(() => {
    return {
      // Internal links (id references and any `/`-rooted link) use the router;
      // external links open in a new tab.
      a({ href, children, ...rest }) {
        if (href && href.startsWith("/")) {
          const isIdRef = (rest as { "data-id-ref"?: string })["data-id-ref"];
          return (
            <Link
              to={href}
              state={fromTree ? { from: "tree" } : undefined}
              className={
                isIdRef
                  ? "font-mono text-accent hover:text-accent-hover"
                  : "text-accent hover:text-accent-hover"
              }
            >
              {children}
            </Link>
          );
        }
        return (
          <a
            href={href}
            target="_blank"
            rel="noreferrer"
            className="text-accent hover:text-accent-hover"
          >
            {children}
          </a>
        );
      },
      // Wide tables scroll horizontally inside their own container so the page
      // body never scrolls sideways.
      table({ children }) {
        return (
          <div className="not-prose my-6 overflow-x-auto rounded-lg border border-border-default">
            <table className="w-full min-w-max border-collapse text-sm">
              {children}
            </table>
          </div>
        );
      },
    };
  }, [fromTree]);

  const rehypePlugins = useMemo(() => {
    const href = (target: IdTarget): string =>
      `/projects/${slug}/documents/${target.type}/${target.doc_id}`;
    return [
      rehypeHighlight,
      [
        rehypeIdLinks,
        { resolve: (ref: string) => resolveRef(refMap, ref), href },
      ],
    ] as const;
  }, [refMap, slug]);

  if (loading) {
    return (
      <div className="text-text-secondary">
        <p>Loading document...</p>
      </div>
    );
  }

  if (error || !doc) {
    return (
      <div className="text-text-secondary">
        <p className="text-status-blocked">Error: {error ?? "Not found"}</p>
        <Link
          to={`/projects/${slug}/documents`}
          className="mt-2 inline-block text-accent hover:text-accent-hover"
        >
          Back to documents
        </Link>
      </div>
    );
  }

  const syncDate = new Date(doc.synced_at);
  const formattedSync = syncDate.toLocaleDateString("en-GB", {
    day: "2-digit",
    month: "short",
    year: "numeric",
  });

  // Build breadcrumb ancestors (furthest first for display)
  const ancestors = related?.parents ? [...related.parents].reverse() : [];

  const hasParents = related !== null && related.parents.length > 0;
  const hasChildren = related !== null && related.children.length > 0;
  const dependsOn = related?.depends_on ?? [];
  const dependents = related?.dependents ?? [];
  const hasDependsOn = dependsOn.length > 0;
  const hasDependents = dependents.length > 0;
  const hasRelationships =
    hasParents || hasChildren || hasDependsOn || hasDependents;

  // Split metadata into promoted (known v3 fields) and the remaining generic rows.
  const promotedMetadata = doc.metadata
    ? PROMOTED_METADATA.filter(([key]) => doc.metadata?.[key])
    : [];
  const genericMetadata = doc.metadata
    ? Object.entries(doc.metadata).filter(([key]) => !PROMOTED_KEYS.has(key))
    : [];

  return (
    <div className="flex gap-6">
      {/* Main content */}
      <div className="min-w-0 flex-1">
        <nav className="mb-4 flex items-center gap-1 text-sm text-text-tertiary">
          <Link to={`/projects/${slug}`} className="hover:text-accent">
            Project
          </Link>
          <span>/</span>
          <Link
            to={fromTree ? `/projects/${slug}/tree` : `/projects/${slug}/documents`}
            className="hover:text-accent"
          >
            {fromTree ? "Tree View" : "Documents"}
          </Link>
          {ancestors.map((parent) => (
            <span key={parent.doc_id} className="flex items-center gap-1">
              <span>/</span>
              <Link
                to={`/projects/${slug}/documents/${parent.type}/${parent.doc_id}`}
                state={fromTree ? { from: "tree" } : undefined}
                className="hover:text-accent"
              >
                {idHead(parent.doc_id) ?? parent.doc_id}
              </Link>
            </span>
          ))}
        </nav>

        {(doc.unverified || doc.same_person_review) && (
          <p className="mb-3 text-sm text-status-blocked">
            {doc.unverified ? "A criterion was not checked. " : ""}
            {doc.same_person_review ? "The reviewer is the author." : ""}
          </p>
        )}
        <h1 className="font-display text-2xl font-bold text-text-primary">
          {doc.title}
        </h1>

        {/* Metadata bar */}
        <div className="mt-2 flex flex-wrap items-center gap-3 text-sm text-text-tertiary">
          <TypeBadge type={doc.type} />
          <span className="font-mono">{doc.file_path}</span>
          <span>Synced {formattedSync}</span>
        </div>

        {/* Parsed metadata header card */}
        <DocumentMetaCard fields={parsed.fields} />

        {/* Markdown content */}
        <article className="prose prose-lens mt-6 max-w-[75ch]">
          <Markdown
            remarkPlugins={[remarkGfm]}
            rehypePlugins={rehypePlugins as never}
            components={markdownComponents}
          >
            {parsed.body}
          </Markdown>
        </article>
      </div>

      {/* Sidebar */}
      <aside className="w-64 shrink-0">
        <div className="rounded-lg border border-border-default bg-bg-surface p-4">
          <h3 className="mb-3 font-display text-sm font-semibold text-text-primary">
            Properties
          </h3>

          <dl className="space-y-2 text-sm">
            <div>
              <dt className="text-text-tertiary">Status</dt>
              <dd className="mt-0.5">
                <StatusBadge status={doc.status} />
              </dd>
            </div>

            {doc.owner && (
              <div>
                <dt className="text-text-tertiary">Owner</dt>
                <dd className="text-text-primary">{doc.owner}</dd>
              </div>
            )}

            {doc.priority && (
              <div>
                <dt className="text-text-tertiary">Priority</dt>
                <dd className="text-text-primary">{doc.priority}</dd>
              </div>
            )}

            {doc.story_points != null && (
              <div>
                <dt className="text-text-tertiary">Story Points</dt>
                <dd className="text-text-primary">{doc.story_points}</dd>
              </div>
            )}

            {doc.epic && (
              <div>
                <dt className="text-text-tertiary">Epic</dt>
                <dd className="text-text-primary">{doc.epic}</dd>
              </div>
            )}

            {doc.story && (
              <div>
                <dt className="text-text-tertiary">Story</dt>
                <dd className="text-text-primary">{doc.story}</dd>
              </div>
            )}

            {promotedMetadata.map(([key, label]) => (
              <div key={key}>
                <dt className="text-text-tertiary">{label}</dt>
                <dd className="text-text-primary">{doc.metadata![key]}</dd>
              </div>
            ))}

            {genericMetadata.map(([key, value]) => (
              <div key={key}>
                <dt className="text-text-tertiary capitalize">{key}</dt>
                <dd className="text-text-primary">{value}</dd>
              </div>
            ))}
          </dl>
        </div>

        {/* Relationships panel */}
        {hasRelationships && (
          <div className="mt-4 rounded-lg border border-border-default bg-bg-surface p-4">
            <h3 className="mb-3 font-display text-sm font-semibold text-text-primary">
              Relationships
            </h3>

            {hasParents && (
              <div className="mb-3">
                <h4 className="mb-1 text-xs font-medium text-text-tertiary">
                  Parents
                </h4>
                <div className="-mx-2 space-y-0.5">
                  {related!.parents.map((p) => (
                    <RelatedDocLink key={p.doc_id} item={p} slug={slug!} fromTree={fromTree} />
                  ))}
                </div>
              </div>
            )}

            {hasChildren && (
              <div className={hasDependsOn || hasDependents ? "mb-3" : ""}>
                <h4 className="mb-1 text-xs font-medium text-text-tertiary">
                  Children
                </h4>
                <div className="-mx-2 space-y-0.5">
                  {related!.children.map((c) => (
                    <RelatedDocLink key={c.doc_id} item={c} slug={slug!} fromTree={fromTree} />
                  ))}
                </div>
              </div>
            )}

            {hasDependsOn && (
              <div className={hasDependents ? "mb-3" : ""}>
                <h4 className="mb-1 text-xs font-medium text-text-tertiary">
                  Depends on
                </h4>
                <div className="-mx-2 space-y-0.5">
                  {dependsOn.map((d) => (
                    <RelatedDocLink key={d.doc_id} item={d} slug={slug!} fromTree={fromTree} />
                  ))}
                </div>
              </div>
            )}

            {hasDependents && (
              <div>
                <h4 className="mb-1 text-xs font-medium text-text-tertiary">
                  Dependents
                </h4>
                <div className="-mx-2 space-y-0.5">
                  {dependents.map((d) => (
                    <RelatedDocLink key={d.doc_id} item={d} slug={slug!} fromTree={fromTree} />
                  ))}
                </div>
              </div>
            )}
          </div>
        )}
      </aside>
    </div>
  );
}
