from annotation_quality_lab.audit import audit_rows


def test_agreement_and_disagreement_are_reported():
    rows = [
        {"item_id": "1", "annotator": "a", "label": "yes"},
        {"item_id": "1", "annotator": "b", "label": "yes"},
        {"item_id": "2", "annotator": "a", "label": "yes"},
        {"item_id": "2", "annotator": "b", "label": "no"},
    ]
    result = audit_rows(rows, "a", "b")
    assert result["paired_items"] == 2
    assert result["raw_agreement"] == 0.5
    assert len(result["review_queue"]) == 1


def test_missing_pair_is_queued():
    rows = [{"item_id": "1", "annotator": "a", "label": "yes"}]
    result = audit_rows(rows, "a", "b")
    assert result["review_queue"][0]["reason"] == "missing annotator pair"
