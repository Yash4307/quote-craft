const $ = (id) => document.getElementById(id);
const symbols = { USD: '$', INR: '₹', GBP: '£', EUR: '€' };
const serviceDetails = {
  website: ['a focused discovery session', 'a strategic page structure', 'responsive design and build'],
  branding: ['a brand positioning workshop', 'a visual identity direction', 'a practical brand guide'],
  content: ['a messaging discovery session', 'conversion-led copy', 'two refinement rounds'],
  social: ['a content direction session', 'a tailored content calendar', 'ready-to-publish creative'],
  design: ['a focused creative direction', 'polished design concepts', 'production-ready final files'],
  consulting: ['a focused working session', 'a prioritized action plan', 'a follow-up implementation roadmap']
};
function money(value, currency) { return `${symbols[currency]}${Math.round(value).toLocaleString('en-US')}`; }
function esc(value) { const d = document.createElement('div'); d.textContent = value; return d.innerHTML; }
function generate(e) {
  e.preventDefault();
  const freelancer = $('freelancer').value.trim(), client = $('client').value.trim(), service = $('service').value;
  const goal = $('goal').value.trim(), price = Number($('price').value), timeline = Number($('timeline').value), currency = $('currency').value;
  const details = serviceDetails[service], serviceName = $('service').selectedOptions[0].text;
  const starter = Math.round(price * .7), plus = Math.round(price * 1.35);
  $('output').innerHTML = `<div class="proposal-head"><p class="eyebrow">PROJECT PROPOSAL</p><h3>${esc(serviceName)} for ${esc(client)}</h3><div class="proposal-meta">Prepared by ${esc(freelancer)} · ${timeline} week${timeline === 1 ? '' : 's'}</div></div><div class="proposal-body"><h4>THE OPPORTUNITY</h4><p>${esc(client)} is looking to ${esc(goal.charAt(0).toLowerCase() + goal.slice(1))}.</p><h4>WHAT WE’LL CREATE</h4><p>Over ${timeline} week${timeline === 1 ? '' : 's'}, ${esc(freelancer)} will deliver ${details[0]}, ${details[1]}, and ${details[2]}. The work is built around a simple aim: a result that feels considered and does its job.</p><h4>WAYS TO WORK TOGETHER</h4><div class="tiers"><div class="tier"><b>Essential</b><strong>${money(starter, currency)}</strong><span>The focused foundation</span></div><div class="tier recommended"><b>Recommended</b><strong>${money(price, currency)}</strong><span>The complete scope</span></div><div class="tier"><b>Expanded</b><strong>${money(plus, currency)}</strong><span>More support & polish</span></div></div><h4>NEXT STEP</h4><p>To reserve the project, reply with your preferred option. Work begins with a 50% deposit; the remaining balance is due on delivery.</p><div class="output-actions"><button class="button primary" id="copy-proposal">Copy proposal</button><button class="button ghost" id="copy-email">Copy email</button></div></div>`;
  $('copy-proposal').onclick = (event) => copyText($('output').innerText, 'Proposal copied', event.currentTarget);
  $('copy-email').onclick = (event) => copyText(`Hi ${client},\n\nI put together a proposal for your ${serviceName.toLowerCase()} project. It outlines the goal, what’s included, and three ways we can work together.\n\nMy recommendation is the Complete scope at ${money(price, currency)}. If that feels right, reply here and I’ll send over the agreement and deposit invoice.\n\nBest,\n${freelancer}`, 'Email copied', event.currentTarget);
  $('output').scrollIntoView({ behavior: 'smooth', block: 'start' });
}
function copyText(text, label, button) { navigator.clipboard.writeText(text).then(() => { const original = button.textContent; button.textContent = '✓ ' + label; setTimeout(() => button.textContent = original, 1600); }); }
$('proposal-form').addEventListener('submit', generate);
const dialog = $('settings-dialog');
$('settings').onclick = () => { $('checkout-url').value = localStorage.getItem('quotecraft-checkout') || ''; dialog.showModal(); };
$('save-settings').onclick = () => { const url = $('checkout-url').value.trim(); if (url && /^https:\/\//.test(url)) { localStorage.setItem('quotecraft-checkout', url); $('upgrade-link').href = url; } };
const saved = localStorage.getItem('quotecraft-checkout'); if (saved) $('upgrade-link').href = saved;
