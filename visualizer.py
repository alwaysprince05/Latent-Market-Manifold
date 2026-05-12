import plotly.graph_objects as go
import plotly.io as pio
import pandas as pd
import numpy as np

def plot_3d_trajectory(latent, color_by, labels=None, title='3D Latent Market Manifold', colorscale='Plasma'):
    """
    Plot a 3D trajectory in latent space with color using Plotly for browser interaction.
    """
    x, y, z = latent[:,0], latent[:,1], latent[:,2]
    
    # Create the scatter plot for the points
    scatter = go.Scatter3d(
        x=x, y=y, z=z,
        mode='markers+lines',
        marker=dict(
            size=4,
            color=color_by,
            colorscale=colorscale,
            opacity=0.8,
            colorbar=dict(title='Volatility', tickfont=dict(color='white'))
        ),
        line=dict(
            color='rgba(255, 255, 255, 0.4)',
            width=2
        ),
        name='Market Trajectory'
    )
    
    layout = go.Layout(
        title=dict(
            text=title,
            font=dict(color='white', size=24),
            x=0.5
        ),
        scene=dict(
            xaxis=dict(title='Latent X', backgroundcolor="black", color='white', gridcolor="gray"),
            yaxis=dict(title='Latent Y', backgroundcolor="black", color='white', gridcolor="gray"),
            zaxis=dict(title='Latent Z', backgroundcolor="black", color='white', gridcolor="gray"),
            bgcolor='black'
        ),
        paper_bgcolor='black',
        margin=dict(l=0, r=0, b=0, t=50),
        showlegend=False
    )
    
    fig = go.Figure(data=[scatter], layout=layout)
    
    # Save to HTML and open in browser
    output_path = 'manifold_projection.html'
    fig.write_html(output_path)
    print(f"Visualization saved to {output_path}")
    
    # Return the path so we can open it
    return output_path

