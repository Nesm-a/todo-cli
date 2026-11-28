import os, tempfile, unittest, io, contextlib
import todo

class TodoTest(unittest.TestCase):
    def test_flow(self):
        todo.DB = os.path.join(tempfile.mkdtemp(), "t.json")
        todo.main(["add", "buy milk"]); todo.main(["add", "study"])
        todo.main(["done", "1"]); todo.main(["rm", "2"])
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            todo.main(["list"])
        self.assertIn("1. [x] buy milk", buf.getvalue())
        self.assertEqual(todo.main(["done", "9"]), 1)

if __name__ == "__main__":
    unittest.main()
