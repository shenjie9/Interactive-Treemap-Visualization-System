"""
Trees for Treemap

=== Module Description ===
This module contains the basic tree interface required by the treemap
visualiser.
"""
from __future__ import annotations

import math
import os
from random import randint
from typing import List, Tuple, Optional


class TMTree:
    """A TreeMappableTree: a tree that is compatible with the treemap
    visualiser.

    === Public Attributes ===
    rect:
        The pygame rectangle representing this node in the treemap
        visualization.
    data_size:
        The size of the data represented by this tree.

    === Private Attributes ===
    _colour:
        The RGB colour value of the root of this tree.
    _name:
        The root value of this tree, or None if this tree is empty.
    _subtrees:
        The subtrees of this tree.
    _parent_tree:
        The parent tree of this tree; i.e., the tree that contains this tree
        as a subtree, or None if this tree is not part of a larger tree.
    _expanded:
        Whether or not this tree is considered expanded for visualization.

    === Representation Invariants ===
    - data_size >= 0
    - If _subtrees is not empty, then data_size is equal to the sum of the
      data_size of each subtree.

    - _colour's elements are each in the range 0-255.

    - If _name is None, then _subtrees is empty, _parent_tree is None, and
      data_size is 0.
      This setting of attributes represents an empty tree.

    - if _parent_tree is not None, then self is in _parent_tree._subtrees

    - if _expanded is True, then _parent_tree._expanded is True
    - if _expanded is False, then _expanded is False for every tree
      in _subtrees
    - if _subtrees is empty, then _expanded is False
    """

    rect: Tuple[int, int, int, int]
    data_size: int
    _colour: Tuple[int, int, int]
    _name: str
    _subtrees: List[TMTree]
    _parent_tree: Optional[TMTree]
    _expanded: bool

    def __init__(self, name: str, subtrees: List[TMTree],
                 data_size: int = 0) -> None:
        """Initialize a new TMTree with a random colour and the provided <name>.

        If <subtrees> is empty, use <data_size> to initialize this tree's
        data_size.

        If <subtrees> is not empty, ignore the parameter <data_size>,
        and calculate this tree's data_size instead.

        Set this tree as the parent for each of its subtrees.

        Precondition: if <name> is None, then <subtrees> is empty.
        """
        self.rect = (0, 0, 0, 0)
        self._name = name
        self._subtrees = subtrees[:]
        self._parent_tree = None

        self._expanded = False

        # 1. Initialize self._colour and self.data_size, according to the
        # docstring.
        self._colour = (randint(0, 255), randint(0, 255), randint(0, 255))
        # For leaves, use the explicit data_size. For internal nodes, ignore
        # the explicit data_size and compute the total from the children.
        if self._subtrees:
            self.data_size = sum(subtree.data_size for subtree in self._subtrees)
        else:
            self.data_size = data_size

        # Set this tree as the parent for each of its subtrees.
        for subtree in self._subtrees:
            subtree._parent_tree = self

    def is_empty(self) -> bool:
        """Return True iff this tree is empty.
        """
        return self._name is None

    def get_parent(self) -> Optional[TMTree]:
        """Returns the parent of this tree.
        """
        return self._parent_tree

    def update_rectangles(self, rect: Tuple[int, int, int, int]) -> None:
        """Update the rectangles in this tree and its descendents using the
        treemap algorithm to fill the area defined by pygame rectangle <rect>.
        """
        # Empty trees and zero-sized data should not appear in the visualizer.
        if self.is_empty() or self.data_size == 0:
            self.rect = (0, 0, 0, 0)
        elif not self._subtrees:
            self.rect = rect
        else:
            self.rect = rect
            self._update_rectangle_helper(rect)

    def _update_rectangle_helper(self, rect: Tuple[int, int, int, int]) -> None:
        x_coordinate = rect[0]
        y_coordinate = rect[1]
        width = rect[2]
        height = rect[3]
        if not self._expanded:
            self.rect = rect
        else:
            # if there is a sizeable file in the folder
            x_update = 0
            y_update = 0
            for subtree in self._subtrees[:-1]:
                # for every file in folder except the last
                internal_size = subtree.data_size
                total_size = self.data_size
                ratio = internal_size / total_size
                if width >= height:
                    width_updated = math.floor(width * ratio)
                    subtree.update_rectangles((
                        x_coordinate + x_update,
                        y_coordinate + y_update,
                        width_updated,
                        height))
                    x_update += width_updated
                else:
                    height_updated = math.floor(height * ratio)
                    subtree.update_rectangles((x_coordinate + x_update,
                                               y_coordinate + y_update,
                                               width, height_updated))
                    y_update += height_updated
            # for the last file in folder
            self._subtrees[-1].update_rectangles((x_coordinate + x_update,
                                                  y_coordinate + y_update,
                                                  width - x_update,
                                                  height - y_update))

    def get_rectangles(self) -> List[Tuple[Tuple[int, int, int, int],
                                           Tuple[int, int, int]]]:
        """Return a list with tuples for every leaf in the displayed-tree
        rooted at this tree. Each tuple consists of a tuple that defines the
        appropriate pygame rectangle to display for a leaf, and the colour
        to fill it with.
        """
        # if the folder is empty
        if self.is_empty():
            return []
        # if the folder is not expanded
        elif not self._expanded:
            return [(self.rect, self._colour)]
        # if the folder only has one file
        elif not self._subtrees:
            return [(self.rect, self._colour)]
        # if the folder has more than one file
        else:
            files = []
            for subtree in self._subtrees:
                files.extend(subtree.get_rectangles())
            return files

    def get_tree_at_position(self, pos: Tuple[int, int]) -> Optional[TMTree]:
        """Return the leaf in the displayed-tree rooted at this tree whose
        rectangle contains position <pos>, or None if <pos> is outside of this
        tree's rectangle.

        If <pos> is on the shared edge between two or more rectangles,
        always return the leftmost and topmost rectangle (wherever applicable).
        """
        position_x = pos[0]
        position_y = pos[1]
        x_coordinate = self.rect[0]
        y_coordinate = self.rect[1]
        width = self.rect[2]
        height = self.rect[3]

        # for non-existent files
        if self.is_empty() or self.data_size == 0:
            return None
        # if position is outside the tree's rectangle
        elif (position_x < x_coordinate or position_x >= x_coordinate + width) \
                or (position_y < y_coordinate
                    or position_y >= y_coordinate + height):
            return None
        # if the selected item is a file
        elif (len(self._subtrees)) == 0:
            return self
        # if the selected item is not expanded
        elif not self._expanded:
            return self
        # if the selected item is expanded
        else:
            for subtree in self._subtrees:
                selected_file = subtree.get_tree_at_position(pos)
                if selected_file is not None:
                    return selected_file
            return None

    def update_data_sizes(self) -> int:
        """Update the data_size for this tree and its subtrees, based on the
        size of their leaves, and return the new size.

        If this tree is a leaf, return its size unchanged.
        """
        # if the selected item is a file then return file size
        if (len(self._subtrees)) == 0:
            # if selected is nameless
            if self.is_empty():
                return 0
            else:
                return self.data_size
        # if selected item is a folder, return sum of file size
        else:
            folder_size = 0
            for subtree in self._subtrees:
                folder_size += subtree.update_data_sizes()
            self.data_size = folder_size
            return folder_size

    def move(self, destination: TMTree) -> None:
        """If this tree is a leaf, and <destination> is not a leaf, move this
        tree to be the last subtree of <destination>. Otherwise, do nothing.
        """
        if self._subtrees or destination is None or not destination._subtrees:
            return
        if self._parent_tree is None:
            return

        old_parent = self._parent_tree
        old_parent._subtrees.remove(self)
        destination._subtrees.append(self)
        self._parent_tree = destination
        self._find_root().update_data_sizes()

    def change_size(self, factor: float) -> None:
        """Change the value of this tree's data_size attribute by <factor>.

        Always round up the amount to change, so that it's an int, and
        some change is made.

        Do nothing if this tree is not a leaf.
        """
        # this item is a folder
        if self._subtrees:
            pass
        # this item is a file
        else:
            value_change = self.data_size * abs(factor)
            if factor > 0:
                value_change = math.ceil(value_change)
            elif factor < 0:
                value_change = math.floor(-value_change)
            else:
                value_change = 0
            # check if the data size is greater than 1
            if self.data_size + value_change <= 1:
                self.data_size = 1
            else:
                self.data_size = self.data_size + value_change

            root = self._find_root()
            if root:
                root.update_data_sizes()

    def _find_root(self) -> Optional[TMTree]:
        """Find the root of the tree
        """
        curr = self
        while curr._parent_tree is not None:
            curr = curr._parent_tree
        return curr

    def delete_self(self) -> bool:
        """Removes the current node from the visualization and
        returns whether the deletion was successful.

        Only do this if this node has a parent tree.

        Do not set self._parent_tree to None, because it might be used
        by the visualiser to go back to the parent folder.
        """
        # if the current item doesn't have a parent folder
        if not self._parent_tree:
            return False
        # if the current item has a parent folder
        else:
            parent = self._parent_tree
            root = self._find_root()
            parent._subtrees.remove(self)
            root.update_data_sizes()
            root.update_rectangles(root.rect)
            return True

    def expand(self) -> None:
        """Expand the given folder
        """
        if self._subtrees:
            self._expanded = True
            self.update_rectangles(self.rect)
        return None

    def expand_all(self) -> None:
        """Expand the folder and all folders inside
        """
        if self._subtrees:
            self.expand()
            for subtree in self._subtrees:
                subtree.expand_all()
        return None

    def collapse(self) -> None:
        """Collapse this tree's parent and all of that parent's descendants.
        """
        if self._parent_tree is not None:
            self._parent_tree._collapse_subtree()
            self._parent_tree.update_rectangles(self._parent_tree.rect)

    def _collapse_subtree(self) -> None:
        """Collapse this tree and every descendant of this tree.
        """
        self._expanded = False
        for subtree in self._subtrees:
            subtree._collapse_subtree()

    def collapse_all(self) -> None:
        """Collapse the entire tree containing this tree.
        """
        self._find_root()._collapse_subtree()
        self._find_root().update_rectangles(self._find_root().rect)

    # Methods for the string representation
    def get_path_string(self) -> str:
        """
        Return a string representing the path containing this tree
        and its ancestors, using the separator for this OS between each
        tree's name.
        """
        if self._parent_tree is None:
            return self._name
        else:
            return self._parent_tree.get_path_string() + \
                self.get_separator() + self._name

    def get_separator(self) -> str:
        """Return the string used to separate names in the string
        representation of a path from the tree root to this tree.
        """
        raise NotImplementedError

    def get_suffix(self) -> str:
        """Return the string used at the end of the string representation of
        a path from the tree root to this tree.
        """
        raise NotImplementedError


class FileSystemTree(TMTree):
    """A tree representation of files and folders in a file system.

    The internal nodes represent folders, and the leaves represent regular
    files (e.g., PDF documents, movie files, Python source code files, etc.).

    The _name attribute stores the *name* of the folder or file, not its full
    path. E.g., store 'assignments', not '/Users/Diane/csc148/assignments'

    The data_size attribute for regular files is simply the size of the file,
    as reported by os.path.getsize.
    """

    def __init__(self, path: str) -> None:
        """Store the file tree structure contained in the given file or folder.

        Precondition: <path> is a valid path for this computer.
        """
        name = os.path.basename(path)
        subtrees = []

        if os.path.isdir(path):
            files_list = os.listdir(path)
            for file in files_list:
                subtrees.append(FileSystemTree(os.path.join(path, file)))
            super().__init__(name, subtrees, 0)
        else:
            data_size = os.path.getsize(path)
            super().__init__(name, subtrees, data_size)

    def get_separator(self) -> str:
        """Return the file separator for this OS.
        """
        return os.sep

    def get_suffix(self) -> str:
        """Return the final descriptor of this tree.
        """

        def convert_size(data_size: float, suffix: str = 'B') -> str:
            suffixes = {'B': 'kB', 'kB': 'MB', 'MB': 'GB', 'GB': 'TB'}
            if data_size < 1024 or suffix == 'TB':
                return f'{data_size:.2f}{suffix}'
            return convert_size(data_size / 1024, suffixes[suffix])

        components = []
        if len(self._subtrees) == 0:
            components.append('file')
        else:
            components.append('folder')
            components.append(f'{len(self._subtrees)} items')
        components.append(convert_size(self.data_size))
        return f' ({", ".join(components)})'
    