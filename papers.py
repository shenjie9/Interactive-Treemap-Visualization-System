"""Modelling CS Education research paper data

=== Module Description ===
This module contains the class, PaperTree, which is used to model data on
publications in a particular area of Computer Science Education research.
This data is adapted from a dataset presented at SIGCSE 2019.
You can find the full dataset here: https://www.brettbecker.com/sigcse2019/
"""
import csv
import os
from typing import List, Dict
from tm_trees import TMTree

# Filename for the dataset
DATA_FILE = 'research_papers.csv'


class PaperTree(TMTree):
    """A tree representation of Computer Science Education research paper data.

    === Private Attributes ===

    _authors:
        the authors of the paper
    _doi:
        the url of the paper

    These should store information about this paper's <authors> and <doi>.

    === Inherited Attributes ===
    rect:
        The pygame rectangle representing this node in the treemap
        visualization.
    data_size:
        The size of the data represented by this tree.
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
    - All TMTree RIs are inherited.
    """

    _authors: str
    _doi: str

    def __init__(self, name: str, subtrees: List[TMTree], authors: str = '',
                 doi: str = '', citations: int = 0, by_year: bool = True,
                 all_papers: bool = False) -> None:
        """Initialize a new PaperTree with the given <name> and <subtrees>, 
        <authors> and <doi>, and with <citations> as the size of the data.

        If <all_papers> is True, then this tree is to be the root of the paper
        tree. In that case, load data about papers from DATA_FILE to build the
        tree.

        If <all_papers> is False, Do NOT load new data.

        <by_year> indicates whether or not the first level of subtrees should be
        the years, followed by each category, subcategory, and so on. If
        <by_year> is False, then the year in the dataset is simply ignored.
        """
        self._doi = doi
        self._authors = authors

        if not all_papers:
            super().__init__(name, subtrees, citations)
        else:
            super().__init__(name, _build_tree_from_dict(_load_papers_to_dict
                                                         (by_year)), citations)

    def get_separator(self) -> str:
        """Return the string used to separate names in the string
        representation of a path from the tree root to this tree.
        """
        return ":"

    def get_suffix(self) -> str:
        """Return the string used at the end of the string representation of
        a path from the tree root to this tree.
        """
        if not self._subtrees:
            return " (Paper)"
        else:
            return " (Category)"


def _load_papers_to_dict(by_year: bool = True) -> Dict:
    """Return a nested dictionary of the data read from the papers dataset file.

    If <by_year>, then use years as the roots of the subtrees of the root of
    the whole tree. Otherwise, ignore years and use categories only.
    """

    # open the file and converting it to a readable csv file to python
    with open(os.path.join(os.path.dirname(__file__), DATA_FILE), "r", newline='') as file:
        file.readline()
        csv_files = csv.reader(file)
        data = {}

        # go over each row in the cvs file and track corresponding data type
        for row in csv_files:
            if row:
                authors = row[0]
                title = row[1]
                year = row[2]
                categories = row[3].split(": ")
                doi = row[4]
                citations = row[5]

                if by_year:
                    temp = [year]
                    temp.extend(categories)
                    categories = temp
                    _make_dict(authors, title, categories, doi,
                               citations, data)
                else:
                    _make_dict(authors, title, categories, doi,
                               citations, data)
        return data


def _make_dict(authors: str, title: str, categories: list, doi: str,
               citations: str, data: dict) -> None:
    """Helper function for _load_papers_to_dict
    """
    temp = data
    for category in categories:
        if category not in temp.keys():
            temp[category] = {}
        temp = temp[category]

    temp[title] = {}
    temp = temp[title]
    temp["authors"] = authors
    temp["name"] = title
    temp["doi"] = doi
    temp["citations"] = int(citations)


def _build_tree_from_dict(nested_dict: Dict) -> List[PaperTree]:
    """Return a list of trees from the nested dictionary <nested_dict>.
    """
    if not nested_dict:
        return []
    elif "authors" in nested_dict.keys():
        return [PaperTree(nested_dict["name"], [], nested_dict["authors"],
                          nested_dict["doi"], nested_dict["citations"])]
    else:
        tree = []
        for name, file in nested_dict.items():
            tree.append(PaperTree(name, _build_tree_from_dict(file)))
        return tree
