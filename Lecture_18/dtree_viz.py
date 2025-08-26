# dtree_viz.py

from dtreeviz.trees import dtreeviz

def visualize_tree(model, X, y, feature_names, class_names,
                   target_name='Target', orientation='TD', colors=None,
                   label_fontsize=14, ticks_fontsize=10, scale=1.0):
    """
    Wrapper for dtreeviz to visualize a decision tree.
    """
    return dtreeviz(
        model, X, y,
        feature_names=feature_names,
        target_name=target_name,
        class_names=class_names,
        orientation=orientation,
        colors={'classes': colors} if colors else None,
        label_fontsize=label_fontsize,
        ticks_fontsize=ticks_fontsize,
        scale=scale
    )
