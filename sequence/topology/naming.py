"""Shared naming conventions for network entities.

Network construction and generation protocols use these functions to generate
consistent names for channels, BSM nodes, BSM components, and detectors.
"""


def get_qchannel_name(source: str, destination: str) -> str:
    """Return the name for a directed quantum channel.

    Args:
        source (str): Name of the sending node.
        destination (str): Name of the receiving node.

    Returns:
        str: Channel name in the form ``qc-{source}-{destination}``.
    """
    return f"qc-{source}-{destination}"


def get_cchannel_name(source: str, destination: str) -> str:
    """Return the name for a directed classical channel.

    Args:
        source (str): Name of the sending node.
        destination (str): Name of the receiving node.

    Returns:
        str: Channel name in the form ``cc-{source}-{destination}``.
    """
    return f"cc-{source}-{destination}"


def get_bsm_node_name(node1: str, node2: str) -> str:
    """Return the name of the intermediate BSM node for a quantum connection.

    Args:
        node1 (str): Name of the first endpoint node.
        node2 (str): Name of the second endpoint node. Endpoint order is preserved.

    Returns:
        str: BSM node name in the form ``BSM.{node1}.{node2}``.
    """
    return f"BSM.{node1}.{node2}"


def get_bsm_name(node_name: str) -> str:
    """Return the name of a node's BSM component.

    Args:
        node_name (str): Name of the node containing the BSM component.

    Returns:
        str: BSM component name in the form ``{node_name}.BSM``.
    """
    return f"{node_name}.BSM"


def get_detector_name(bsm_name: str, index: int) -> str:
    """Return the name of a BSM detector.

    Args:
        bsm_name (str): Name of the BSM component containing the detector.
        index (int): Zero-based index of the detector within the BSM component.

    Returns:
        str: Detector name in the form ``{bsm_name}_{index}``.
    """
    return f"{bsm_name}_{index}"
