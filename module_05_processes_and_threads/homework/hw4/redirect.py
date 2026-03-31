"""
Иногда возникает необходимость перенаправить вывод в нужное нам место внутри программы по ходу её выполнения.
Реализуйте контекстный менеджер, который принимает два IO-объекта (например, открытые файлы)
и перенаправляет туда стандартные потоки stdout и stderr.

Аргументы контекстного менеджера должны быть непозиционными,
чтобы можно было ещё перенаправить только stdout или только stderr.
"""
import io
import traceback
import sys
from types import TracebackType
from typing import Type, Literal, IO, Optional, TextIO


class Redirect:
    def __init__(self, *, new_stdout: Optional[TextIO] = None, new_stderr: Optional[TextIO] = None) -> None:
        self.new_stdout = new_stdout
        self.new_stderr = new_stderr

    def __enter__(self):
        self.old_stdout = sys.stdout
        self.old_stderr = sys.stderr

        if self.new_stdout is not None:
            sys.stdout = self.new_stdout
        if self.new_stderr is not None:
            sys.stderr = self.new_stderr

        return self

    def __exit__(
            self,
            exc_type: Type[BaseException] | None,
            exc_val: BaseException | None,
            exc_tb: TracebackType | None
    ) -> bool:

        if exc_type is not None and self.new_stderr is not None:
            sys.stderr.write(traceback.format_exc())

        sys.stdout = self.old_stdout
        sys.stderr = self.old_stderr

        if self.new_stdout is not None:
            self.new_stdout.flush()
        if self.new_stderr is not None:
            self.new_stderr.flush()

        if self.new_stderr:
            return True
        return False


with open('new_stdout.txt', 'w', encoding='utf-8') as new_stdout_file, \
     open('new_stderr.txt', 'w', encoding='utf-8') as new_stderr_file:

    with Redirect(new_stdout=new_stdout_file, new_stderr=new_stderr_file) as redirect_obj:
        print('Hello stdout.txt')
        print('Hello stderr.txt', file=sys.stderr)
        # raise Exception('Hello stderr.txt') # python все равно выводит ошибку в основной поток stderr


print('Hello old stdout')
# raise Exception('Hello old stderr')

