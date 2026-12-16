import os
import shutil
import tempfile

import pytest

from file_renamer import rename_files


@pytest.fixture
def temp_test_dir():
    """Creates a temporary directory with dummy files for testing."""
    test_dir = tempfile.mkdtemp()
    
    # Create sample files
    filenames = ["file 1.txt", "image.png", "notes 2024.md", "no_extension"]
    for fname in filenames:
        with open(os.path.join(test_dir, fname), 'w') as f:
            f.write("dummy content")
            
    yield test_dir
    
    # Cleanup
    shutil.rmtree(test_dir)

def test_dry_run_does_not_modify_files(temp_test_dir):
    """Ensure dry_run=True returns changes but doesn't touch the filesystem."""
    original_files = set(os.listdir(temp_test_dir))
    
    changes = rename_files(temp_test_dir, prefix="test_", replace_spaces=True, dry_run=True)
    
    current_files = set(os.listdir(temp_test_dir))
    assert current_files == original_files
    assert len(changes) > 0
    # check structure of return
    assert changes[0][0] == "file 1.txt"
    assert changes[0][1] == "test_file_1.txt"

def test_space_replacement(temp_test_dir):
    """Test replacing spaces with underscores."""
    rename_files(temp_test_dir, replace_spaces=True, dry_run=False)
    
    files = os.listdir(temp_test_dir)
    assert "file_1.txt" in files
    assert "file 1.txt" not in files
    assert "notes_2024.md" in files

def test_prefix_suffix(temp_test_dir):
    """Test adding prefix and suffix."""
    rename_files(temp_test_dir, prefix="PRE_", suffix="_SUF", replace_spaces=False, dry_run=False)
    
    files = os.listdir(temp_test_dir)
    assert "PRE_file 1_SUF.txt" in files
    assert "PRE_image_SUF.png" in files

def test_empty_directory():
    """Test handling of an empty directory."""
    test_dir = tempfile.mkdtemp()
    try:
        changes = rename_files(test_dir, prefix="x", dry_run=True)
        assert changes == []
    finally:
        shutil.rmtree(test_dir)

def test_non_existent_directory():
    """Test handling of a non-existent directory path."""
    changes = rename_files("path/that/does/not/exist/12345", dry_run=True)
    assert changes == []
