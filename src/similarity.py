import torch.nn.functional as F


def calculate_similarity(embedding1, embedding2):

    similarity = F.cosine_similarity(
        embedding1,
        embedding2,
        dim=0
    )

    return similarity.item()
