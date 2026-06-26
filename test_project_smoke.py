from tm_trees import TMTree, FileSystemTree
from papers import PaperTree


def assert_sizes(tree):
    if tree._subtrees:
        assert tree.data_size == sum(st.data_size for st in tree._subtrees)
        for st in tree._subtrees:
            assert st._parent_tree is tree
            assert_sizes(st)


def test_papers_load_from_any_cwd(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    t = PaperTree('CS1', [], all_papers=True, by_year=True)
    assert t.data_size == 5048
    assert len(t._subtrees) == 45
    assert_sizes(t)


def test_filesystem_rectangles_and_boundaries():
    t = FileSystemTree('example-directory/workshop')
    t.expand_all()
    t.update_rectangles((0, 0, 100, 100))
    rects = t.get_rectangles()
    assert rects
    assert t.get_tree_at_position((100, 50)) is None
    assert t.get_tree_at_position((50, 100)) is None
    assert t.get_tree_at_position((0, 0)) is not None


def test_leaf_expand_does_not_violate_invariant():
    t = FileSystemTree('example-directory/workshop/draft.pptx')
    t.expand()
    assert not t._expanded


def test_move_and_delete_update_sizes():
    t = FileSystemTree('example-directory/workshop')
    t.expand_all()
    leaf = next(st for st in t._subtrees[0]._subtrees if st._name == 'reading.md')
    dest = t._subtrees[2]              # activities folder
    old_root_size = t.data_size
    leaf_size = leaf.data_size
    leaf.move(dest)
    assert leaf._parent_tree is dest
    assert t.data_size == old_root_size
    assert leaf in dest._subtrees
    assert_sizes(t)
    assert leaf.delete_self()
    assert t.data_size == old_root_size - leaf_size
    assert leaf not in dest._subtrees
    assert_sizes(t)
