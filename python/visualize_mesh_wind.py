#!/usr/bin/env python3
"""
Visualize 3D mesh (STL) file.
Takes STL file as input and produces a picture visualization.
"""

import argparse
import sys
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
try:
    from stl import mesh
except ImportError:
    print("Error: numpy-stl is required. Install with: pip install numpy-stl")
    sys.exit(1)


def load_stl(stl_path):
    """Load STL mesh file."""
    try:
        stl_mesh = mesh.Mesh.from_file(stl_path)
        return stl_mesh
    except Exception as e:
        print(f"Error loading STL file: {e}")
        sys.exit(1)


def visualize_mesh(stl_path, output_path, alpha=1.0, facecolor='lightblue', edgecolor='darkblue'):
    """
    Visualize STL mesh.
    
    Parameters:
    -----------
    stl_path : str
        Path to STL mesh file
    output_path : str
        Path to save the output image
    alpha : float
        Transparency of the mesh (default: 1.0, fully opaque)
    facecolor : str
        Face color of the mesh (default: 'lightblue')
    edgecolor : str
        Edge color of the mesh (default: 'darkblue')
    """
    # Load data
    print(f"Loading STL mesh from {stl_path}...")
    stl_mesh = load_stl(stl_path)
    
    # Create figure
    fig = plt.figure(figsize=(16, 12))
    ax = fig.add_subplot(111, projection='3d')
    
    # Plot STL mesh
    print("Plotting STL mesh...")
    # Get vertices
    vertices = stl_mesh.vectors.reshape(-1, 3)
    
    # Create Poly3DCollection for mesh
    mesh_collection = Poly3DCollection(
        stl_mesh.vectors,
        alpha=alpha,
        facecolor=facecolor,
        edgecolor=edgecolor,
        linewidths=0.1
    )
    ax.add_collection3d(mesh_collection)
    
    # Set axis labels
    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.set_zlabel('Z')
    ax.set_title('3D Mesh Visualization')
    
    # Set axis limits based on mesh vertices
    if len(vertices) > 0:
        x_range = [vertices[:, 0].min(), vertices[:, 0].max()]
        y_range = [vertices[:, 1].min(), vertices[:, 1].max()]
        z_range = [vertices[:, 2].min(), vertices[:, 2].max()]
        
        # Set limits with some padding
        padding = 0.1  # 10% padding
        x_center = (x_range[0] + x_range[1]) / 2
        y_center = (y_range[0] + y_range[1]) / 2
        z_center = (z_range[0] + z_range[1]) / 2
        
        x_span = x_range[1] - x_range[0]
        y_span = y_range[1] - y_range[0]
        z_span = z_range[1] - z_range[0]
        max_span = max(x_span, y_span, z_span)
        
        # Use equal aspect ratio based on mesh span
        ax.set_xlim(x_center - max_span/2 * (1 + padding), 
                   x_center + max_span/2 * (1 + padding))
        ax.set_ylim(y_center - max_span/2 * (1 + padding), 
                   y_center + max_span/2 * (1 + padding))
        ax.set_zlim(z_center - max_span/2 * (1 + padding), 
                   z_center + max_span/2 * (1 + padding))
        
        print(f"Mesh bounds: X[{x_range[0]:.2f}, {x_range[1]:.2f}], "
              f"Y[{y_range[0]:.2f}, {y_range[1]:.2f}], "
              f"Z[{z_range[0]:.2f}, {z_range[1]:.2f}]")
    
    # Save figure
    print(f"Saving visualization to {output_path}...")
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"Visualization saved successfully!")
    
    # Optionally show plot
    # plt.show()


def main():
    parser = argparse.ArgumentParser(
        description='Visualize 3D mesh (STL) file'
    )
    parser.add_argument('stl', type=str, help='Path to STL mesh file')
    parser.add_argument('-o', '--output', type=str, default='mesh_visualization.png',
                       help='Output image path (default: mesh_visualization.png)')
    parser.add_argument('--alpha', type=float, default=1.0,
                       help='Mesh transparency (0.0-1.0, default: 1.0)')
    parser.add_argument('--facecolor', type=str, default='lightblue',
                       help='Face color of the mesh (default: lightblue)')
    parser.add_argument('--edgecolor', type=str, default='darkblue',
                       help='Edge color of the mesh (default: darkblue)')
    
    args = parser.parse_args()
    
    visualize_mesh(
        args.stl,
        args.output,
        alpha=args.alpha,
        facecolor=args.facecolor,
        edgecolor=args.edgecolor
    )


if __name__ == '__main__':
    main()
