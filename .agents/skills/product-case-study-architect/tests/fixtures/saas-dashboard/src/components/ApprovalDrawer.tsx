import React, { useState } from "react";

export function ApprovalDrawer({ isLoading, errorMessage, onRetry }: { isLoading: boolean; errorMessage?: string; onRetry: () => void }) {
  const [notes, setNotes] = useState("");
  return (
    <aside role="dialog" aria-modal="true" aria-busy={isLoading} aria-label="Invoice Review Drawer">
      {errorMessage ? (
        <div role="alert">
          <p>{errorMessage}</p>
          <button type="button" onClick={onRetry}>Retry</button>
        </div>
      ) : null}
      <textarea aria-label="Rejection or review notes" value={notes} onChange={(e) => setNotes(e.target.value)} />
    </aside>
  );
}
