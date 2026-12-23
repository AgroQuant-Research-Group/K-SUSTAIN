# Data and Privacy

The only bundled data file is [`synthetic_demo.csv`](../data/synthetic_demo.csv). Its field codes use the `SYN-` prefix; all records and values are invented for education and software demonstration.

The application does not use field maps or spatial data. It does not bundle observed commercial yield records or empirical study findings. In local use, uploaded CSV files are read in memory by the current app session and are not transmitted or written to disk by this app. In a remote deployment, the upload is sent to the server running Streamlit. The app code does not save it to disk, but the host, network, or deployment may apply its own logging, access, and retention controls. Review those controls before uploading confidential data.

The distribution includes only files belonging to this Open release; the folder contains no Git history, environment files, or credentials.
