# OpenDev Comments

This repository contains python scripts for examining possible factors that increase the amount of comments left on a change request on [OpenDev](https://review.opendev.org).

## Prerequisites 

All the Python packages necessary to run the scripts in this repository are detailed in `requirements.txt`.

To install these requirements, run the following command

```sh
pip install -r requirements.txt
```

## Running

The data collection is done by `data_collector.py`. To run execute the command 

```sh
python3 -m data_collector
```

The data is written to `data.json`. 

To create figures for visualizing the data, run 

```sh
python3 -m data_analyzer
```

This command will create 7 figures which are located in ./figures/