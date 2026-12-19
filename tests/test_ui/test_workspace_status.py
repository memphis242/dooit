from datetime import datetime, timedelta

from rich.color import Color

from tests.test_ui.ui_base import run_pilot


async def test_workspace_status_background():
    async with run_pilot() as pilot:
        tree = pilot.app.workspace_tree
        workspace_id = tree.add_workspace()
        other_id = tree.add_workspace()
        await pilot.pause()

        async def check_selection(normal, selected):
            tree.refresh_options()
            for target, color in ((workspace_id, selected), (other_id, normal)):
                tree.highlight_id(target)
                await pilot.pause()
                segments = list(tree.render_line(0))
                assert segments
                assert all(
                    segment.style and segment.style.bgcolor == Color.parse(color)
                    for segment in segments
                )

        await check_selection("#245a39", "#368054")
        todo = tree._renderers[workspace_id].model.add_todo()
        await check_selection("#695514", "#907217")
        todo.due = datetime.now() - timedelta(days=1)
        todo.save()
        await check_selection("#702b2b", "#ad4949")
        todo.toggle_complete()
        await check_selection("#245a39", "#368054")
