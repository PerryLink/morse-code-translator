"""CLI命令接口"""

import click
from rich.console import Console
from rich.panel import Panel
from . import core

console = Console()


@click.group(invoke_without_command=True)
@click.pass_context
@click.option("-e", "--encode", "encode_text", help="编码文本为摩尔斯电码")
@click.option("-d", "--decode", "decode_text", help="解码摩尔斯电码为文本")
@click.option("-o", "--output", "output_file", help="输出到文件")
@click.option("-i", "--interactive", is_flag=True, help="交互模式")
def main(ctx, encode_text, decode_text, output_file, interactive):
    """摩尔斯电码翻译器 - 秘密通信工具"""

    if interactive:
        interactive_mode()
        return

    if encode_text:
        result = core.encode(encode_text)
        display_result("编码结果", result, output_file)
    elif decode_text:
        result = core.decode(decode_text)
        display_result("解码结果", result, output_file)
    elif ctx.invoked_subcommand is None:
        click.echo(ctx.get_help())


@main.command()
@click.argument("text")
@click.option("-o", "--output", "output_file", help="输出到文件")
def encode(text, output_file):
    """编码文本为摩尔斯电码"""
    result = core.encode(text)
    display_result("编码结果", result, output_file)


@main.command()
@click.argument("morse")
@click.option("-o", "--output", "output_file", help="输出到文件")
def decode(morse, output_file):
    """解码摩尔斯电码为文本"""
    result = core.decode(morse)
    display_result("解码结果", result, output_file)


def display_result(title, result, output_file=None):
    """显示结果"""
    console.print(Panel(result, title=title, border_style="green"))

    if output_file:
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(result)
        console.print(f"[green]已保存到: {output_file}[/green]")


def interactive_mode():
    """交互模式"""
    console.print(
        Panel(
            "摩尔斯电码翻译器 - 交互模式\n" "输入 'e:文本' 进行编码\n" "输入 'd:摩尔斯码' 进行解码\n" "输入 'q' 退出",
            border_style="cyan",
        )
    )

    while True:
        try:
            user_input = input("\n> ").strip()

            if user_input.lower() == "q":
                console.print("[yellow]再见![/yellow]")
                break

            if user_input.startswith("e:"):
                text = user_input[2:].strip()
                result = core.encode(text)
                console.print(f"[green]编码: {result}[/green]")
            elif user_input.startswith("d:"):
                morse = user_input[2:].strip()
                result = core.decode(morse)
                console.print(f"[green]解码: {result}[/green]")
            else:
                console.print("[red]无效输入! 使用 'e:文本' 或 'd:摩尔斯码'[/red]")

        except KeyboardInterrupt:
            console.print("\n[yellow]再见![/yellow]")
            break
        except Exception as e:
            console.print(f"[red]错误: {e}[/red]")


if __name__ == "__main__":
    main()
