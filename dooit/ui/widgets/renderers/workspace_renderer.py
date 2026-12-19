from .base_renderer import BaseRenderer, Workspace
from ..inputs.model_inputs import WorkspaceDescription


class WorkspaceRender(BaseRenderer[Workspace]):
    @property
    def model(self) -> Workspace:
        return self._model

    def post_init(self):
        self.description = WorkspaceDescription(self.model)

    def make_renderable(self):
        table = super().make_renderable()
        workspaces = [self.model]
        todos = []
        while workspaces:
            workspace = workspaces.pop()
            workspaces.extend(workspace.workspaces)
            todos.extend(workspace.todos)

        pending = False
        overdue = False
        while todos:
            todo = todos.pop()
            todos.extend(todo.todos)
            pending |= todo.is_pending
            overdue |= todo.is_overdue

        if overdue:
            table.style = "white on #702b2b"
        elif pending:
            table.style = "white on #695514"
        else:
            table.style = "white on #245a39"
        return table
