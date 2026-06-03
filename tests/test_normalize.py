from pathlib import Path

from psychopy_export_cleaner.normalize import clean_psychopy_csv, write_clean_csv


def test_clean_psychopy_csv_detects_common_columns(tmp_path: Path):
    path = tmp_path / "psychopy.csv"
    path.write_text(
        "participant,condition,image,key_resp.keys,key_resp.rt,image.started\n"
        "s01,cue,cue.png,space,0.45,1.20\n"
        "s01,stim,stim.png,, ,2.50\n"
        "s01,blank,blank.png,,,\n",
        encoding="utf-8",
    )

    result = clean_psychopy_csv(path)

    assert len(result.rows) == 2
    assert result.skipped_rows == 1
    assert result.rows[0]["trial_type"] == "cue"
    assert result.rows[0]["response"] == "space"


def test_write_clean_csv(tmp_path: Path):
    input_path = tmp_path / "psychopy.csv"
    output_path = tmp_path / "clean.csv"
    input_path.write_text(
        "participant,condition,image.started\ns01,cue,1.0\n",
        encoding="utf-8",
    )

    result = clean_psychopy_csv(input_path)
    write_clean_csv(result, output_path)

    assert output_path.read_text(encoding="utf-8").splitlines()[0].startswith("participant")

