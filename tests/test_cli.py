"""CLI测试"""

from click.testing import CliRunner
from morse_code_translator.cli import main


def test_encode_command():
    runner = CliRunner()
    result = runner.invoke(main, ['encode', 'SOS'])
    assert result.exit_code == 0
    assert '... --- ...' in result.output


def test_decode_command():
    runner = CliRunner()
    result = runner.invoke(main, ['decode', '... --- ...'])
    assert result.exit_code == 0
    assert 'SOS' in result.output


def test_encode_shorthand():
    runner = CliRunner()
    result = runner.invoke(main, ['-e', 'Hello'])
    assert result.exit_code == 0
    assert '....' in result.output


def test_decode_shorthand():
    runner = CliRunner()
    result = runner.invoke(main, ['-d', '.... . .-.. .-.. ---'])
    assert result.exit_code == 0
    assert 'HELLO' in result.output


def test_output_to_file(tmp_path):
    runner = CliRunner()
    output_file = tmp_path / "output.txt"
    result = runner.invoke(main, ['encode', 'Test', '-o', str(output_file)])
    assert result.exit_code == 0
    assert output_file.exists()
    content = output_file.read_text(encoding='utf-8')
    assert '- . ... -' in content
