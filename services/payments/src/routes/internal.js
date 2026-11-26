// Back-office endpoint. No edge rule routes to it and no service calls it.
const express = require('express');
const store = require('../store');

const router = express.Router();

function reconciliation(req, res) {
  res.json(store.totals());
}

router.get('/reconciliation', reconciliation);

module.exports = router;
