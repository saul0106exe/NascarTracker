<div align="center">

# 🏁NascarTracker🏁

A work in-progress data driven tracker and analytics application for NASCAR's top three national series (Cup Series, O'Reilly Auto Parts Series, and FedEx Freight Truck Series). This project will use 2020 to present day data from [Lap Raptor Data](https://www.lapraptor.com/dashboard/) to generate driver ratings, detailed analytics, AI-powered prediction tool and a special feature that I will be revealing at a later date and more.

This project is my reworked and expanded version of [NDRS25](https://github.com/saul0106exe/NascarDriverRatingSystem2025)

<div align="left">

## Planned Features
<ul>
  <li>
    <strong>Driver Rating System:</strong>
    <ul>
      <li>Custom seasonal and race performance ratings for drivers based on race data.</li>
    </ul>
  </li>
  <li>
    <strong>AI-Powered Prediction Tool:</strong>
    <ul>
      <li>Machine learning models to predict race outcomes and driver performance.</li>
    </ul>
  </li>
  <li>
    <strong>Driver Statistics:</strong>
    <ul>
      <li>Comprehensive career, seasonal, and track-specific driver stats across all three series.</li>
    </ul>
  </li>
</ul>

## Current Progress
- Downloaded CSV race data files from 2020 season through 2026 seasons
- Added an event info JSON files for 2020 Cup Series
- Built a small utility tool to scrape and extract unique driver names from all CSV files
    - Going to be used for asset collecting

## Looking towards the future (Next Steps)
- Make more even JSON files to cover the other two series in the 2020 season and to cover till present day
- Collect assests
    - Driver Images
    - Driver Numbers
    - Track Map
    & more
- Begin developing fetures
- Begin developing main hub/dashboard

### Current File Structure  (Set to Change)

```
/project_root
    |
    ├── assets/
    ├── race_data/
    |       ├── 2020
    |       |   ├── div1_2020
    |       |   |       ├── 02.09.2020_daytona_cup.csv
    |       |   |       ├── {other race data}
    |       |   |       ├── div1_20_races.json
    |       |   ├── div2_2020
    |       |   ├── div3_2020
    |       ├── 2021
    |       ├── 20..
    ├── scrape_drivers.py
    └── {other utilities}
```

