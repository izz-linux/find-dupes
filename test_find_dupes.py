import os
import tempfile
import shutil
import pytest
from find_dupes import find_duplicates

def create_file(path, content):
    with open(path, 'wb') as f:
        f.write(content)

def test_no_duplicates(capsys):
    with tempfile.TemporaryDirectory() as tmpdir:
        create_file(os.path.join(tmpdir, 'a.txt'), b'foo')
        create_file(os.path.join(tmpdir, 'b.txt'), b'bar')
        find_duplicates(tmpdir)
        captured = capsys.readouterr()
        assert 'No duplicate files found.' in captured.out

def test_with_duplicates(capsys):
    with tempfile.TemporaryDirectory() as tmpdir:
        content = b'same content'
        create_file(os.path.join(tmpdir, 'a.txt'), content)
        create_file(os.path.join(tmpdir, 'b.txt'), content)
        create_file(os.path.join(tmpdir, 'c.txt'), b'different')
        find_duplicates(tmpdir)
        captured = capsys.readouterr()
        assert 'Duplicate files:' in captured.out
        assert 'a.txt' in captured.out
        assert 'b.txt' in captured.out
        assert 'c.txt' not in captured.out

def test_nested_duplicates(capsys):
    with tempfile.TemporaryDirectory() as tmpdir:
        os.mkdir(os.path.join(tmpdir, 'sub'))
        content = b'nested'
        create_file(os.path.join(tmpdir, 'a.txt'), content)
        create_file(os.path.join(tmpdir, 'sub', 'b.txt'), content)
        find_duplicates(tmpdir)
        captured = capsys.readouterr()
        assert 'Duplicate files:' in captured.out
        assert 'a.txt' in captured.out
        assert 'b.txt' in captured.out

def test_unreadable_file(monkeypatch, capsys):
    with tempfile.TemporaryDirectory() as tmpdir:
        file_path = os.path.join(tmpdir, 'bad.txt')
        create_file(file_path, b'data')
        # Simulate unreadable file
        monkeypatch.setattr('builtins.open', lambda *a, **k: (_ for _ in ()).throw(PermissionError('denied')))
        find_duplicates(tmpdir)
        captured = capsys.readouterr()
        assert 'Could not hash' in captured.out
