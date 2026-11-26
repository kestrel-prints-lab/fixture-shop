const express = require('express');
const store = require('../store');
const provider = require('../provider');

const router = express.Router();

function createPayment(req, res) {
  const { order_id: orderId, amount_cents: amountCents } = req.body;
  res.status(201).json(store.savePayment(orderId, amountCents));
}

async function createRefund(req, res) {
  const { order_id: orderId, amount_cents: amountCents } = req.body;
  const providerRef = await provider.requestProviderRefund(orderId, amountCents);
  res.status(201).json(store.saveRefund(orderId, amountCents, providerRef));
}

function getRefund(req, res) {
  const refund = store.findRefund(req.params.id);
  if (!refund) return res.status(404).json({ error: 'not found' });
  return res.json(refund);
}

router.post('/payments', createPayment);
router.post('/refunds', createRefund);
router.get('/refunds/:id', getRefund);

module.exports = router;
