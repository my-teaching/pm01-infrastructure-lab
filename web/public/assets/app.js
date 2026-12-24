'use strict';

let unitCode = '';
const $ = (id) => document.getElementById(id);

async function api(path, options = {}) {
  const response = await fetch(path, { ...options, headers: { 'Content-Type': 'application/json', ...(options.headers || {}) } });
  const data = await response.json();
  if (!response.ok) throw new Error(data.error || `HTTP ${response.status}`);
  return data;
}

function el(name, className = '', value = '') {
  const element = document.createElement(name);
  if (className) element.className = className;
  if (value) element.textContent = value; // Данные заявки выводим как текст, не HTML.
  return element;
}

function renderTicket(ticket) {
  const li = el('li', 'ticketItem');
  li.append(el('div', 'ticketTitle', `#${ticket.id} · ${ticket.title}`));
  li.append(el('div', 'meta', `${ticket.unit_code} · ${ticket.category} · приоритет ${ticket.priority}`));
  const bar = el('div', 'statusbar');
  bar.append(el('span', 'pill', ticket.status));
  const actions = el('div', 'ticketActions');
  if (ticket.status !== 'resolved') {
    const button = el('button', 'tiny', ticket.status === 'open' ? 'В работу' : 'Решено');
    button.type = 'button';
    button.addEventListener('click', async () => {
      try {
        await api(`/api/tickets/${ticket.id}/status`, { method: 'PATCH', body: JSON.stringify({ status: ticket.status === 'open' ? 'in_progress' : 'resolved' }) });
        await refreshTickets();
      } catch (error) { $('message').textContent = `Ошибка: ${error.message}`; }
    });
    actions.append(button);
  }
  bar.append(actions);
  li.append(bar);
  return li;
}

async function refreshTickets() {
  try {
    const data = await api('/api/tickets');
    const list = $('ticketList');
    list.replaceChildren();
    $('count').textContent = `${data.count} заявок`;
    if (!data.tickets.length) list.append(el('li', 'empty', 'Пока нет заявок. Создайте первую!'));
    for (const ticket of data.tickets) list.append(renderTicket(ticket));
  } catch (error) {
    $('ticketList').replaceChildren(el('li', 'empty', `Не удалось получить заявки: ${error.message}`));
  }
}

async function initialize() {
  try {
    const info = await api('/api/info');
    unitCode = info.unit_code;
    $('company').textContent = info.company;
    $('unit').textContent = `${info.unit_name} · вариант ${info.variant} · ${info.unit_code}`;
    const health = await api('/api/health');
    $('health').textContent = health.database === 'connected' ? 'API и база данных работают' : 'Проверить БД';
    $('dot').classList.add('ok');
    await refreshTickets();
  } catch (error) {
    $('health').textContent = `Проблема сервиса: ${error.message}`;
    $('dot').classList.add('error');
    $('unit').textContent = 'Проверьте docker compose ps и журналы приложения.';
  }
}

$('ticketForm').addEventListener('submit', async (event) => {
  event.preventDefault();
  if (!unitCode) return;
  const title = $('title').value.trim();
  $('createBtn').disabled = true;
  try {
    const result = await api('/api/tickets', {
      method: 'POST',
      body: JSON.stringify({ title, unit_code: unitCode, category: $('category').value, priority: $('priority').value })
    });
    $('message').textContent = `Заявка #${result.ticket.id} создана (HTTP 201).`;
    $('title').value = '';
    await refreshTickets();
  } catch (error) { $('message').textContent = `Ошибка создания: ${error.message}`; }
  finally { $('createBtn').disabled = false; }
});
$('refresh').addEventListener('click', refreshTickets);
initialize();
