export const CATEGORIES = ['Оборудование','Сеть','ПО','Доступ'];
export const PRIORITIES = ['low','normal','high'];
export const STATUSES = ['open','in_progress','resolved'];

// Нужны понятные ошибки, чтобы увидеть причину в API-клиенте.
export function validateTicket(value) {
  if (!value || typeof value !== 'object' || Array.isArray(value)) return 'Нужен JSON-объект';
  if (typeof value.title !== 'string' || value.title.trim().length < 5 || value.title.trim().length > 120) return 'Название: от 5 до 120 символов';
  if (typeof value.unit_code !== 'string' || !/^[A-Z]{2}-[0-9]{2}$/.test(value.unit_code)) return 'Неверный код подразделения';
  if (value.category !== undefined && !CATEGORIES.includes(value.category)) return 'Неизвестная категория';
  if (value.priority !== undefined && !PRIORITIES.includes(value.priority)) return 'Неизвестный приоритет';
  return null;
}

export function validateStatus(status) {
  return STATUSES.includes(status);
}
