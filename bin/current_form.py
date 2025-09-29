# 表だっては使わないが、openpyxlが必要
import pandas as pd
import treelib as tl


def create_tree_node(excel_file):
    nid = 4
    df = pd.read_excel(excel_file, header=None)
    n_row, n_col = df.shape

    # Treeのルートノード作成
    tree = tl.Tree()
    tree.create_node("Meteorite", "-")

    # スタックを使って親を判定
    path = [0] * n_col
    for l in range(n_row):
        for col in range(n_col):
            label = df.iloc[l, col]
            # print(l, col, cell)
            if pd.notna(label):
                id_node = df.iloc[l, nid] if pd.notna(df.iloc[l, nid]) else label
                parent = "-" if col == 0 else path[col - 1]
                tree.create_node(label, id_node, parent=parent)
                path[col] = id_node
                # print(l, col, parent, val)
                break
    return tree


str_tree = ""


def html_render(tree, node):
    global str_tree
    str_tree += "<li>\n"
    if node.is_leaf():
        str_tree += "<a href='#' id='%s' onclick='meteo_class(this); return false;'>\n" % node.tag
        str_tree += "<i class='far fa-file'></i>\n"
        str_tree +="%s\n"%node.tag
        str_tree += "</a>\n"
    else:
        str_tree += "<i class='far fa-folder'></i>\n"
        str_tree +="%s\n"%node.tag
    nid = node.identifier
    children = tree.children(nid)
    if len(children) != 0:
        str_tree += "<ul>\n"
        for child in children:
            html_render(tree, child)
        str_tree += "</ul>\n"


def main():
    global str_tree
    str_tree = ""
    # Create Meteorite Tree
    tree = create_tree_node("../data/current_tree.xlsx")
    tree.show(key=lambda node: node.identifier)

    # Treeのul, ilの作成
    Chondrite_root = tree.get_node("Chondrite")
    Primitive_achondrite_root = tree.get_node("Primitive achondrite")
    Achondrite_root = tree.get_node("Achondrite")
    str_tree = ""
    html_render(tree, Chondrite_root)
    str_tree1 = str_tree
    str_tree = ""
    html_render(tree, Primitive_achondrite_root )
    str_tree2 = str_tree
    str_tree = ""
    html_render(tree, Achondrite_root)
    str_tree3 = str_tree

    # テンプレの読込
    with open("../data/query_template.html", "r") as f:
        query_template = f.read()

    # 差込
    query_template = query_template.replace("##TREE1##", str_tree1)
    query_template = query_template.replace("##TREE2##", str_tree2)
    query_template = query_template.replace("##TREE3##", str_tree3)

    # Output File
    with open("../data/query_form.html", "w") as f:
        f.write(query_template)


if __name__ == "__main__":
    main()
