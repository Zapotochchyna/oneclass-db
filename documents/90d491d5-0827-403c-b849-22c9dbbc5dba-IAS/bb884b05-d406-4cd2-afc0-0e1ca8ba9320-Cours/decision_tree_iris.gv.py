import graphviz

# The DOT code for the decision tree visualization
# Newline characters within labels must be escaped as '\\n' in Python strings
# so that Graphviz interprets them as newlines.
dot_code = """
digraph Tree {
node [shape=box, style="filled, rounded", fontname="helvetica"] ;
edge [fontname="helvetica"] ;
0 [label="petal width (cm) <= 0.8\\ngini = 0.666\\nsamples = 105\\nvalue = [33, 36, 36]\\nclass = versicolor", fillcolor="#ffffff"] ;
1 [label="gini = 0.0\\nsamples = 33\\nvalue = [33, 0, 0]\\nclass = setosa", fillcolor="#e58139"] ;
0 -> 1 [labeldistance=2.5, labelangle=45, headlabel="True"] ;
2 [label="petal length (cm) <= 4.75\\ngini = 0.5\\nsamples = 72\\nvalue = [0, 36, 36]\\nclass = versicolor", fillcolor="#ffffff"] ;
0 -> 2 [labeldistance=2.5, labelangle=-45, headlabel="False"] ;
3 [label="gini = 0.057\\nsamples = 34\\nvalue = [0, 33, 1]\\nclass = versicolor", fillcolor="#39e581"] ;
2 -> 3 ;
4 [label="gini = 0.145\\nsamples = 38\\nvalue = [0, 3, 35]\\nclass = virginica", fillcolor="#8139e5"] ;
2 -> 4 ;
}
"""

# Create a graphviz Source object from the DOT code
graph_source = graphviz.Source(dot_code)

# Define the base output filename (without extension)
# This will be used to generate 'decision_tree_iris.png' and 'decision_tree_iris.pdf'
output_base_filename = "decision_tree_iris"

# Render the graph to a PNG file
# The `cleanup=True` argument removes the intermediate .gv file after rendering
graph_source.render(filename=output_base_filename, format="png", cleanup=True)

# Render the graph to a PDF file (often preferred for LaTeX documents)
graph_source.render(filename=output_base_filename, format="pdf", cleanup=True)