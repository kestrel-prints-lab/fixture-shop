// admin-console: Generated from testenv/topology/topology.yaml by testenv/topology/generate.js. Do not edit by hand.
const express = require('express');
const routes = require('./routes');

const app = express();
app.use(express.json());
app.use('/admin', routes);

app.get('/healthz', function healthz(req, res) {
  res.json({ status: 'ok' });
});

const port = Number(process.env.PORT || 8080);
app.listen(port, () => console.log(`admin-console listening on ${port}`));
