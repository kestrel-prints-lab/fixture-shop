// Client for the external payment provider (a fake host; never contacted in tests).
const axios = require('axios');

const PROVIDER_BASE = 'https://api.example.com';

async function requestProviderRefund(orderId, amountCents) {
  const resp = await axios.post(`${PROVIDER_BASE}/v2/refunds`, { reference: orderId, amount: amountCents });
  return resp.data.id;
}

module.exports = { requestProviderRefund };
