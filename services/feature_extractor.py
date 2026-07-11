from services.url_features import get_url_features
from services.keyword_features import get_keyword_features
from services.domain_features import get_domain_features


def extract_features(url):
    """
    Combine all extracted features into one dictionary.
    """

    features = {}

    # URL Features
    features.update(get_url_features(url))

    # Keyword Features
    features.update(get_keyword_features(url))

    # Domain Features
    features.update(get_domain_features(url))

    return features