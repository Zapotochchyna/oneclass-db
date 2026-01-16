import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

# Node definitions
input_nodes_count = 6
latent_nodes_count = 3
output_nodes_count = 6

# X coordinates for layers (Input, Latent, Output)
layer_x_positions = [0, 1, 2]

# Calculate Y coordinates for nodes within each layer
# Distribute input/output nodes evenly
input_y_positions = np.linspace(0, 5, input_nodes_count)
output_y_positions = input_y_positions # Same vertical distribution as input

# Center latent nodes vertically relative to the full y-range of input/output
min_y_overall = np.min(input_y_positions)
max_y_overall = np.max(input_y_positions)
total_y_span = max_y_overall - min_y_overall

# Calculate node spacing; if only one node, spacing doesn't apply directly to range
node_spacing_y = (total_y_span / (input_nodes_count - 1)) if input_nodes_count > 1 else 1.0
latent_layer_height = (latent_nodes_count - 1) * node_spacing_y
latent_y_start = min_y_overall + (total_y_span - latent_layer_height) / 2
latent_y_positions = np.linspace(latent_y_start, latent_y_start + latent_layer_height, latent_nodes_count)

# Store node positions
nodes_coords = {}
for i in range(input_nodes_count):
    nodes_coords[f'i{i+1}'] = (layer_x_positions[0], input_y_positions[i])
for i in range(latent_nodes_count):
    nodes_coords[f'l{i+1}'] = (layer_x_positions[1], latent_y_positions[i])
for i in range(output_nodes_count):
    nodes_coords[f'o{i+1}'] = (layer_x_positions[2], output_y_positions[i])

# Create figure and axes
fig, ax = plt.subplots(figsize=(10, 7))
ax.set_aspect('equal')
ax.set_axis_off() # Hide axes as it's a diagram

# Styling parameters
node_radius = 0.25
horizontal_padding = 0.5
vertical_padding_factor = 0.5 # Factor to determine padding based on node spacing

# Calculate padding for rectangles based on node spacing
rect_vertical_padding = node_spacing_y * vertical_padding_factor

# Draw layer backgrounds (subgraphs)
# Input Layer background
ax.add_patch(patches.Rectangle(
    (layer_x_positions[0] - horizontal_padding, np.min(input_y_positions) - rect_vertical_padding),
    2 * horizontal_padding, # width
    np.max(input_y_positions) - np.min(input_y_positions) + 2 * rect_vertical_padding, # height
    facecolor='pink', edgecolor='none', alpha=0.3, zorder=0
))
ax.text(layer_x_positions[0], np.max(input_y_positions) + rect_vertical_padding + 0.2, 'Input (x)',
        ha='center', va='bottom', fontsize=12)

# Latent Layer background
ax.add_patch(patches.Rectangle(
    (layer_x_positions[1] - horizontal_padding, np.min(latent_y_positions) - rect_vertical_padding),
    2 * horizontal_padding, # width
    np.max(latent_y_positions) - np.min(latent_y_positions) + 2 * rect_vertical_padding, # height
    facecolor='tan', edgecolor='none', alpha=0.3, zorder=0
))
ax.text(layer_x_positions[1], np.max(latent_y_positions) + rect_vertical_padding + 0.2, 'Latent Representation',
        ha='center', va='bottom', fontsize=12)

# Output Layer background
ax.add_patch(patches.Rectangle(
    (layer_x_positions[2] - horizontal_padding, np.min(output_y_positions) - rect_vertical_padding),
    2 * horizontal_padding, # width
    np.max(output_y_positions) - np.min(output_y_positions) + 2 * rect_vertical_padding, # height
    facecolor='pink', edgecolor='none', alpha=0.3, zorder=0
))
ax.text(layer_x_positions[2], np.max(output_y_positions) + rect_vertical_padding + 0.2, "Output (x')",
        ha='center', va='bottom', fontsize=12)

# Draw nodes
for name, (x, y) in nodes_coords.items():
    circle = patches.Circle((x, y), node_radius, color='white', ec='black', lw=1, zorder=1)
    ax.add_patch(circle)

# Draw edges and labels for connections
# Encoder connections (Input to Latent)
encoder_label_x = (layer_x_positions[0] + layer_x_positions[1]) / 2
encoder_label_y_avg = np.mean([np.min(input_y_positions), np.max(input_y_positions),
                               np.min(latent_y_positions), np.max(latent_y_positions)])
for i_node_idx in range(input_nodes_count):
    for l_node_idx in range(latent_nodes_count):
        start_x, start_y = nodes_coords[f'i{i_node_idx+1}']
        end_x, end_y = nodes_coords[f'l{l_node_idx+1}']
        
        # Adjust start/end points to be at the circle edges
        dx = end_x - start_x
        dy = end_y - start_y
        dist = np.sqrt(dx**2 + dy**2)
        if dist == 0: continue 
        start_x_adj = start_x + dx * node_radius / dist
        start_y_adj = start_y + dy * node_radius / dist
        end_x_adj = end_x - dx * node_radius / dist
        end_y_adj = end_y - dy * node_radius / dist

        ax.annotate('', xy=(end_x_adj, end_y_adj), xytext=(start_x_adj, start_y_adj),
                    arrowprops=dict(arrowstyle='->', connectionstyle='arc3,rad=0', color='black', lw=0.5), zorder=0.5)
ax.text(encoder_label_x, encoder_label_y_avg, "Encoder",
        ha='center', va='center', fontsize=12, color='black', weight='bold')

# Decoder connections (Latent to Output)
decoder_label_x = (layer_x_positions[1] + layer_x_positions[2]) / 2
decoder_label_y_avg = np.mean([np.min(latent_y_positions), np.max(latent_y_positions),
                               np.min(output_y_positions), np.max(output_y_positions)])
for l_node_idx in range(latent_nodes_count):
    for o_node_idx in range(output_nodes_count):
        start_x, start_y = nodes_coords[f'l{l_node_idx+1}']
        end_x, end_y = nodes_coords[f'o{o_node_idx+1}']
        
        # Adjust start/end points to be at the circle edges
        dx = end_x - start_x
        dy = end_y - start_y
        dist = np.sqrt(dx**2 + dy**2)
        if dist == 0: continue
        start_x_adj = start_x + dx * node_radius / dist
        start_y_adj = start_y + dy * node_radius / dist
        end_x_adj = end_x - dx * node_radius / dist
        end_y_adj = end_y - dy * node_radius / dist

        ax.annotate('', xy=(end_x_adj, end_y_adj), xytext=(start_x_adj, start_y_adj),
                    arrowprops=dict(arrowstyle='->', connectionstyle='arc3,rad=0', color='black', lw=0.5), zorder=0.5)
ax.text(decoder_label_x, decoder_label_y_avg, "Decoder",
        ha='center', va='center', fontsize=12, color='black', weight='bold')

# Set final plot limits
# Calculate overall min/max for all nodes, backgrounds, and labels
min_x_overall = np.min(layer_x_positions) - horizontal_padding
max_x_overall = np.max(layer_x_positions) + horizontal_padding

min_rect_y = min(np.min(input_y_positions) - rect_vertical_padding,
                 np.min(latent_y_positions) - rect_vertical_padding,
                 np.min(output_y_positions) - rect_vertical_padding)
max_rect_y = max(np.max(input_y_positions) + rect_vertical_padding,
                 np.max(latent_y_positions) + rect_vertical_padding,
                 np.max(output_y_positions) + rect_vertical_padding)

# Add some buffer around the entire diagram
x_buffer = 0.5
y_buffer = 0.7 # Extra buffer for labels above rectangles
ax.set_xlim(min_x_overall - x_buffer, max_x_overall + x_buffer)
ax.set_ylim(min_rect_y - y_buffer, max_rect_y + y_buffer)

fig.tight_layout()

# Save the figure. The original script name suggested 'autoencoder_schema.gv.py',
# so we save to 'autoencoder_schema.png' as a standard image format.
plt.savefig('autoencoder_schema.png', bbox_inches='tight', dpi=300)