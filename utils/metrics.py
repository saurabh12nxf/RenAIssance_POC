import Levenshtein

def calculate_cer(prediction, ground_truth):
    """Calculate Character Error Rate"""
    distance = Levenshtein.distance(prediction, ground_truth)
    cer = (distance / len(ground_truth)) * 100
    return cer

def calculate_wer(prediction, ground_truth):
    """Calculate Word Error Rate"""
    pred_words = prediction.split()
    gt_words = ground_truth.split()
    distance = Levenshtein.distance(' '.join(pred_words), ' '.join(gt_words))
    wer = (distance / len(gt_words)) * 100
    return wer

def calculate_accuracy(prediction, ground_truth):
    """Calculate accuracy percentage"""
    cer = calculate_cer(prediction, ground_truth)
    accuracy = max(0, 100 - cer)
    return accuracy
