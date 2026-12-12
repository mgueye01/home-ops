# Open WebUI staged upgrade: first-stop parent (DRAFT)

Related image update: #4101 (v0.13.5 to v0.14.0). This PR is only the first
maintenance parent. It changes no image or PVC and does not migrate any data.
Merging it intentionally makes Open WebUI unavailable. Keep draft until the
operator can complete or safely abort the bounded maintenance in the same run.
No category-based human approval is requested.

## Qualified prerequisites

The complete production-shaped Helm 5.4.0 package was exercised in a disposable
Git/Flux namespace: exact revisions; absolute Cilium deny; positive all-writer-zero
gate; CSI Retain snapshot; independent retained/candidate claims; full-tree equal
copies; private native v0.14 writes; actual Git revert to stopped retained parent;
private v0.13 recovery and candidate preservation. All disposable resources were
removed. This proves private staged routing, NOT lossless post-admission downgrade.
Operator-local receipt: `~/.hermes/state/home-ops-openwebui-pvc-20261212154721/maintenance-runtime-results.json`.
Fresh preflight: `~/.hermes/state/home-ops-review-20261212T162739Z/`.

## Exact scope and first-stop acceptance

* Existing `default/open-webui` HelmRelease remains the single application owner.
* Keep v0.13.5, original `open-webui` PVC, and ClusterIP Service. Set replicas=0;
  disable HTTPRoute; add explicit Cilium ingress/egress deny for instance open-webui.
* Use localhost exec probes so later private stages cannot depend on denied traffic.
  Disable automatic Helm upgrade remediation and reloader during maintenance.
* Observe the normal push webhook: exact source and app Kustomization merge SHA,
  HelmRelease current observed generation Ready. Do not equate old Ready with applied.
* Enumerate ALL namespace controllers/ReplicaSets/Pods/Jobs/CronJobs/HPA/VolSync
  sources and destinations. Require every app/PVC Pod absent, even Terminating or
  Completed retained Pods, and every related controller at zero in two fresh reads.
* Verify original PVC UID `28c4bc2e-3c46-4b3f-bf34-31465aa2a71c`, Bound state,
  no public route, ClusterIP-only service, and actual Cilium endpoint selection.
* Run the fail-closed read-only `home_ops_openwebui_maintenance_zero_gate.py` with
  this exact merge SHA and accepted package. Do not snapshot if it rejects.

## Bounded continuation (separate PRs, never one combined rollout)

1. After positive stop gate, independently owned Retain snapshot and two PVC clones
   of the entire data tree, including SQLite WAL and vector store. Storage objects
   use prune:false/disabled and stay outside app revert inventory. No implicit restore.
2. Verify stopped full-family byte checksums and bound PVC identities. Merge a
   stopped retained-parent PR, observe its exact revision, and persist the parent SHA.
3. Only then change to v0.14 on the independent candidate PVC, still absolute-denied
   and with no public route. Private native validation only; keep candidate-only
   tasks, history, uploads and complete data tree independently preserved.
4. On candidate failure, revert THAT merged candidate PR through a new Git PR into
   main. Observe Flux return to the exact stopped retained parent; candidate remains
   retained. No Helm rollback, direct workload patch, or old image on migrated data.
5. A separate bounded PR may privately start old image on retained copy after
   all-writer-zero/full-tree/effect gates. Keep route CLOSED. Preserve new candidate
   writes; do not claim they have been merged into the old runtime.
6. Public admission is a separate gate: authenticated full-family native readback,
   autonomous tasks and provider/tool-effect reconciliation, complete candidate
   preservation and safe post-admission failure handling must be qualified first.
   If qualification fails, preserve stores and keep private; never reopen stale
   retained data merely because old health succeeds. No destructive downgrade.

## Safe abort BEFORE any candidate writes

If this first-stop rollout fails or the next prerequisite cannot be established,
stop the batch and revert this merged PR through Git, integrate into main, and
observe Flux exact revision, old Deployment/image, restored route, localhost health
and HTTPS /health. This is safe only while original data was never migrated and
no candidate writes/effects were admitted. After candidate writes, use the staged
stopped-parent revert instead; do NOT revert the original fence blindly.

## Present technical hold

No production maintenance has started. The isolated private-path proof does not
yet qualify public admission or post-admission recovery. The scheduled operator
must resolve that technical gate or qualify an explicitly bounded private-only
maintenance/abort window before marking this PR ready. Never auto-merge this
outage as an ordinary image dependency bump. Reuse accepted fixtures; do not
restart already-passed primitive drills.
