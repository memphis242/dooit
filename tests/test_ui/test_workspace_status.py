from datetime import datetime, timedelta

from tests.test_ui.ui_base import run_pilot


async def test_workspace_status_background():
    async with run_pilot() as pilot:
        tree = pilot.app.workspace_tree
        workspace_id = tree.add_workspace()
        await pilot.pause()

        def assert_background(color):
            tree.refresh_options()
            segments = list(tree.render_line(0))
            assert any(
                segment.text.strip()
                and segment.style is not None
                and str(segment.style.bgcolor).find(color) >= 0
                for segment in segments
            )

        assert_background("#245a39")
        todo = tree._renderers[workspace_id].model.add_todo()
        assert_background("#695514")
        todo.due = datetime.now() - timedelta(days=1)
        todo.save()
        assert_background("#702b2b")
        todo.toggle_complete()
        assert_background("#245a39")
        await pilot.pause()
