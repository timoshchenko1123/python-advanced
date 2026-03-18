# Найденные ошибки в классе Person

## 1. `get_age()` — неверный расчёт
**Тест:** `test_get_age`  
**Ошибка:** `AssertionError: -22 != 22`  
**Было:** `return self.yob - now.year`  
**Исправлено:** `return now.year - self.yob`

## 2. `set_name(name)` — не присваивает
**Тест:** `test_set_name`  
**Ошибка:** `'Pasha' != 'NewName'`  
**Было:** `self.name = self.name`  
**Исправлено:** `self.name = name`

## 3. `is_homeless()` — неверная логика
**Тест:** `test_is_homeless`  
**Ошибка:** `False is not true`  
**Было:** `return self.address is None`  
**Исправлено:** `return self.address == ''`

---

**Всего тестов:** 7
**Багов найдено:** 3
