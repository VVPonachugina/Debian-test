from ete3 import Tree, TreeStyle

t = Tree("my_tree.treefile", format=1)
ts = TreeStyle()
ts.show_leaf_name = True
ts.mode = "r"

t.render("tree_ete3.png", w=800, units="px", tree_style=ts)
print("✅ Готово!")
