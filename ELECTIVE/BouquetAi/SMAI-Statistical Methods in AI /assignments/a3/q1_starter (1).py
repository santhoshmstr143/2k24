import numpy as np
import hashlib

username = "username" #replace with your username (check the assignment instructions for further information)
seed = int(hashlib.sha256(username.encode()).hexdigest(), 16) % (2**32)

def gini_impurity(y):
    if len(y) == 0:
        return 0.0

    _, counts = np.unique(y, return_counts=True)
    probabilities = counts/len(y)

    return 1.0 - np.sum(probabilities**2)

def entropy(y):
    if len(y) == 0:
        return 0.0

    _, counts = np.unique(y, return_counts=True)
    probabilities = counts/len(y)
    probabilities = probabilities[probabilities > 0]

    return -np.sum(probabilities*np.log2(probabilities))

def information_gain(y_parent, y_left, y_right):
    n = len(y_parent)
    n_left = len(y_left)
    n_right = len(y_right)

    if n == 0 or n_left == 0 or n_right == 0:
        return 0.0

    parent_entropy = entropy(y_parent)
    weighted_children = (n_left/n)*entropy(y_left) + (n_right/n)*entropy(y_right)

    return parent_entropy - weighted_children


class TreeNode:
    def __init__(self, feature_index=None, threshold=None, left=None, right=None, prediction=None, class_counts=None):
        self.feature_index = feature_index
        self.threshold = threshold

        self.left = left
        self.right = right

        self.prediction = prediction # Non-None value of prediction means this is a leaf.

        self.class_counts = class_counts

    def is_leaf(self):
        return self.prediction is not None

class DecisionTree:
    def __init__(self, max_depth=None, min_samples_split=2, min_samples_leaf=1, criterion="gini", max_features=None, random_state=None):

        if criterion not in ("gini", "entropy"):
            raise ValueError("criterion must be 'gini' or 'entropy'")

        self.max_depth = max_depth
        self.min_samples_split = min_samples_split
        self.min_samples_leaf = min_samples_leaf
        self.criterion = criterion
        self.max_features = max_features
        self.random_state = random_state

        self.root = None

        self.n_features_ = None
        self.n_classes_ = None
        self.classes_ = None

        self.n_leaves_ = 0
        self.max_depth_ = 0

        self.feature_importances_ = None

        self.rng = np.random.default_rng(seed)


    def fit(self, X, y):
        pass

    def predict(self, X):
        pass

    def predict_proba(self, X):
        pass
    # =========================================================
    # TREE CONSTRUCTION
    # =========================================================

    def _build_tree(self, X, y, depth):
        # 1. Check stopping conditions
        # 2. Select candidate features
        # 3. Find best split
        # 4. Record impurity reduction
        # 5. Recursively construct children

        return TreeNode(feature_index=, threshold=, left=, right=)

    # =========================================================
    # STOPPING CONDITIONS
    # =========================================================

    def _should_stop(self, y, depth):
        pass

    # =========================================================
    # LEAF
    # =========================================================

    def _make_leaf(self, y):
        pass

    # =========================================================
    # IMPURITY
    # =========================================================

    def _impurity(self, y):
        if self.criterion == "gini":
            return gini_impurity(y)

        return entropy(y)

    # =========================================================
    # FEATURE SELECTION
    # =========================================================

    def _select_features(self, n_features):
        pass

    def _find_best_split(self, X, y, feature_indices):
        pass


class RandomForest:
    def __init__(self, n_estimators, max_features, max_depth=None, min_samples_split=2, min_samples_leaf=1, criterion="gini", bootstrap=True, random_state=None):
        self.n_estimators = n_estimators
        self.max_depth = max_depth
        self.max_features = max_features
        self.min_samples_split = min_samples_split
        self.min_samples_leaf = min_samples_leaf
        self.criterion = criterion
        self.bootstrap = bootstrap
        self.random_state = random_state

        self.trees = []
        self.oob_indices = []

        self.classes_ = None
        self.n_classes_ = None
        self.n_features_ = None

        self.oob_predictions_ = None
        self.oob_score_ = None

        self.feature_importances_ = None

        self.rng = np.random.default_rng(seed)

    def fit(self, X, y):
        pass

    def predict(self, X):
        pass

    def predict_proba(self, X):
        pass

    # =========================================================
    # OOB
    # =========================================================

    def _compute_oob_predictions(self, X, y):
        pass

    # =========================================================
    # FEATURE IMPORTANCE
    # =========================================================

    def _aggregate_feature_importance(self):
        pass

    def impurity_feature_importance(self):
        pass

    # =========================================================
    # PERMUTATION IMPORTANCE
    # =========================================================

    def permutation_importance(self, X, y, n_repeats):
        pass
