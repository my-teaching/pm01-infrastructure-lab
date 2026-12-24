// Проверяем поля заявки на коротких примерах. Эти тесты не создают записи в базе.

import test from 'node:test';
import assert from 'node:assert/strict';
import {validateTicket,validateStatus} from './validation.mjs';
test('корректная заявка',()=> assert.equal(validateTicket({title:'Не работает принтер',unit_code:'TS-11'}),null));
test('нельзя принять короткое имя',()=> assert.ok(validateTicket({title:'А',unit_code:'TS-11'})));
test('нельзя принять произвольный код подразделения',()=>assert.ok(validateTicket({title:'Не работает принтер',unit_code:'wrong'})));
test('допустимые статусы',()=> {assert.ok(validateStatus('open'));assert.equal(validateStatus('oops'),false)});
