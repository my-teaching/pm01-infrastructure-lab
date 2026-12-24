// У HTTP и PostgreSQL свои коды ошибок. Клиенту возвращаем статус запроса,
// а код ошибки базы разбираем отдельно на сервере.
export class RequestError extends Error {
  constructor(status, message) {
    super(message);
    this.status = status;
  }
}

export function httpErrorResponse(error) {
  if (error instanceof RequestError && [400, 413].includes(error.status)) {
    return {status: error.status, message: error.message};
  }
  // Подробности сбоя нужны в журнале. Пользователю достаточно общего сообщения.
  return {status: 500, message: 'Ошибка сервера'};
}
