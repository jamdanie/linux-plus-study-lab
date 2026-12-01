# Turn a rack observation into a handoff

Use a rack in the optional paid [Data Center Simulator](https://store.steampowered.com/app/4535710/) or use the free [six-port inventory](../fixtures/port-census/ports.csv). For a game session, record the rack and port labels actually visible. Use unknown when the interface does not establish a port state. A visible cable alone leaves the operational state unresolved.

Run the [port census lab](../labs/port-census.md) with the supplied data first. Then try your own inventory using the same header. To keep unknown ports visible in your handoff, run `awk -F, 'NR > 1 && $3 == "unknown" {print $1, $2}' ports.csv`.

For your portfolio, pair a rack drawing or screenshot with the ranked output. Include the observation time and one sentence explaining why you excluded unknown ports from the down count. Label the supplied inventory as training data if you use it.
