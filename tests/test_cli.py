import json
import sys

import pytest

from ghostrig import cli


@pytest.fixture
def run_demo(monkeypatch, capsys):
    def unexpected_scan():
        pytest.fail("--demo must not probe local hardware")

    monkeypatch.setattr(cli, "scan_local_hardware", unexpected_scan)
    monkeypatch.setenv("COLUMNS", "100")

    def run(*args):
        monkeypatch.setattr(sys, "argv", ["ghostrig", "--demo", *args])
        cli.main()
        return capsys.readouterr().out

    return run


def test_demo_terminal_report(run_demo):
    output = run_demo()
    assert cli.get_demo_profile().hostname in output
    assert "Gaming Score" in output
    assert "Primary Bottleneck" in output


def test_demo_json_report(run_demo):
    report = json.loads(run_demo("--json", "--target-res", "4k", "--budget", "no-limit"))
    assert report["tool"] == "ghostrig"
    assert report["version"]
    assert report["target_resolution"] == "4K"
    assert report["budget_mode"] == "no-limit"
    assert report["hardware"]["hostname"] == cli.get_demo_profile().hostname
    assert 0 <= report["gaming_score"] <= 100
    assert report["primary_bottleneck"]
    assert isinstance(report["recommendations"], list)


@pytest.mark.parametrize("resolution", ["1080p", "1440p", "4k", "competitive"])
@pytest.mark.parametrize("budget", ["value", "no-limit"])
def test_supported_options(resolution, budget):
    args = cli.build_parser().parse_args(["--target-res", resolution, "--budget", budget])
    assert args.target_res == resolution
    assert args.budget == budget


@pytest.mark.parametrize("option", ["--target-res", "--budget"])
def test_invalid_option_value(option, capsys):
    with pytest.raises(SystemExit) as exc:
        cli.build_parser().parse_args([option, "invalid"])
    assert exc.value.code == 2
    assert option in capsys.readouterr().err
