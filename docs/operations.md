# Operations
## Restart
Log in to the stats server and run the nightly script by hand:
```bash
sudo -u stats /opt/reviewer-stats/scripts/nightly.sh
```
## Known issues
* The export fails when the code host is in maintenance.
* The JSON file in /tmp is never cleaned.
Dashboards: [old dashboards](http://dashboards.internal/reviewer-stats)
