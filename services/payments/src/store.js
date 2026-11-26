// In-memory storage for payments and refunds.
const crypto = require('crypto');

const payments = new Map();
const refunds = new Map();

function savePayment(orderId, amountCents) {
  const payment = { id: `pay_${crypto.randomUUID()}`, orderId, amountCents };
  payments.set(payment.id, payment);
  return payment;
}

function saveRefund(orderId, amountCents, providerRef) {
  const refund = { id: `rf_${crypto.randomUUID()}`, orderId, amountCents, providerRef };
  refunds.set(refund.id, refund);
  return refund;
}

function findRefund(id) {
  return refunds.get(id) || null;
}

function totals() {
  let paid = 0;
  let refunded = 0;
  for (const p of payments.values()) paid += p.amountCents;
  for (const r of refunds.values()) refunded += r.amountCents;
  return { paid, refunded, count: payments.size + refunds.size };
}

module.exports = { savePayment, saveRefund, findRefund, totals };
