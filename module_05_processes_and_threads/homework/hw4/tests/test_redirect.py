import io
import sys
import unittest

from module_05_processes_and_threads.homework.hw4.redirect import Redirect


class TestRedirect(unittest.TestCase):
    def test_redirect_stdout_only(self):
        """Проверяет, что работает перенаправление только stdout в файловый‑подобный объект."""

        buffer = io.StringIO()
        with Redirect(new_stdout=buffer):
            print("Hello stdout")
        self.assertEqual(buffer.getvalue(), "Hello stdout\n")

    def test_redirect_stderr_only(self):
        """Проверяет, что работает перенаправление только stderr в файловый‑подобный объект."""

        buffer = io.StringIO()
        with Redirect(new_stderr=buffer):
            print("Hello stderr", file=sys.stderr)
        self.assertEqual(buffer.getvalue(), "Hello stderr\n")

    def test_redirect_stdout_and_stderr(self):
        """Проверяет одновременное перенаправление stdout и stderr в разные потоки."""

        stdout_buf = io.StringIO()
        stderr_buf = io.StringIO()
        with Redirect(new_stdout=stdout_buf, new_stderr=stderr_buf):
            print("stdout line")
            print("stderr line", file=sys.stderr)
        self.assertEqual(stdout_buf.getvalue(), "stdout line\n")
        self.assertEqual(stderr_buf.getvalue(), "stderr line\n")

    def test_restore_original_stdout_stderr(self):
        """Проверяет, что после выхода из блока with sys.stdout и sys.stderr возвращаются к исходным значениям."""

        old_stdout = sys.stdout
        old_stderr = sys.stderr

        stdout_buf = io.StringIO()
        stderr_buf = io.StringIO()

        with Redirect(new_stdout=stdout_buf, new_stderr=stderr_buf):
            print("стандартный вывод внутреннего блока")
            print("стандартный вывод внутреннего блока", file=sys.stderr)

        self.assertIs(sys.stdout, old_stdout)
        self.assertIs(sys.stderr, old_stderr)

    def test_with_no_arguments(self):
        """Проверяет, что Redirect без аргументов работает и не ломает выполнение кода."""

        with Redirect():
            print("ничего не перенаправлено, и ошибки нет")

    def test_with_stdout_only_and_stderr_only_variants(self):
        """Проверяет, что можно вызывать Redirect только с new_stdout или только с new_stderr."""

        stdout_buf = io.StringIO()
        stderr_buf = io.StringIO()

        # Только stdout
        with Redirect(new_stdout=stdout_buf):
            print("stdout only")
        self.assertEqual(stdout_buf.getvalue(), "stdout only\n")

        # Только stderr
        stdout_temp = io.StringIO()
        sys.stdout = stdout_temp
        with io.StringIO() as stdout_preserve:
            sys.stdout = stdout_preserve
            with Redirect(new_stderr=stderr_buf):
                sys.stderr.write("stderr only\n")
        self.assertEqual(stderr_buf.getvalue(), "stderr only\n")

    def test_exception_does_not_break_restore(self):
        """Проверяет, что даже при исключении внутри блока with sys.stdout и sys.stderr возвращаются к исходным значениям."""

        old_stdout = sys.stdout
        old_stderr = sys.stderr

        stdout_buf = io.StringIO()
        stderr_buf = io.StringIO()

        try:
            with Redirect(new_stdout=stdout_buf, new_stderr=stderr_buf):
                print("before raise")
                raise Exception("test error")
        except Exception:
            pass

        self.assertIs(sys.stdout, old_stdout)
        self.assertIs(sys.stderr, old_stderr)


if __name__ == "__main__":
    with open("test_results.txt", "a", encoding="utf-8") as test_file_stream:
        runner = unittest.TextTestRunner(stream=test_file_stream)
        unittest.main(testRunner=runner)
