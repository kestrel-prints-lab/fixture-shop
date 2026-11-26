const express = require('express');
const v1 = require('./routes/v1');
const internal = require('./routes/internal');

const app = express();
app.use(express.json());

app.use('/v1', v1);
app.use('/internal', internal);

app.get('/healthz', (req, res) => res.json({ status: 'ok' }));

const port = Number(process.env.PORT || 8080);
app.listen(port, () => console.log(`payments listening on ${port}`));
