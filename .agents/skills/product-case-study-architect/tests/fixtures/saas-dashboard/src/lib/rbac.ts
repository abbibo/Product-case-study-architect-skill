export type Role = "submitter" | "approver" | "admin" | "viewer";

export function canApproveInvoice(role: Role, submitterId: string, actorId: string): boolean {
  if (submitterId === actorId) return false;
  return role === "approver" || role === "admin";
}
