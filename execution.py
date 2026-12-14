from dash import Input, Output, ctx

from runtime import RuntimeStatus
from stylesheet import stylesheet


def register_execution_callbacks(app, interpreter):

    @app.callback(
        Output("variables-display", "children"),
        Output("output-display", "children"),
        Output("error-display", "children"),
        Output("runtime-status", "children"),
        Output("execution-timer", "disabled"),
        Output("pause", "children"),
        Output("flowchart", "stylesheet"),

        Input("run", "n_clicks"),
        Input("pause", "n_clicks"),
        Input("step", "n_clicks"),
        Input("step-back", "n_clicks"),
        Input("stop", "n_clicks"),
        Input("reset", "n_clicks"),
        Input("execution-timer", "n_intervals"),
        Input("flowchart", "elements"),
        prevent_initial_call=True,
    )
    def update_execution(*args):
        button = ctx.triggered_id  # get what triggered the callback
        runtime = interpreter.runtime

        if button == "run":
            interpreter.start()

        # pause if running, resume if paused
        elif button == "pause":
            if runtime.status == RuntimeStatus.RUNNING:
                interpreter.pause()
            elif runtime.status == RuntimeStatus.PAUSED:
                interpreter.resume()

        # execute one step every time the timer triggers
        elif button == "execution-timer":
            if runtime.status == RuntimeStatus.RUNNING:
                interpreter.step()

        # execute one step and pause
        elif button == "step":
            if runtime.status == RuntimeStatus.IDLE:
                interpreter.start()
            elif runtime.status == RuntimeStatus.PAUSED:
                interpreter.resume()

            interpreter.step()
            interpreter.pause()

        # pause execution and restore the previous step
        elif button == "step-back":
            interpreter.pause()
            interpreter.step_back()

        elif button == "stop":
            interpreter.stop()

        # reset if the user clicks reset or modifies the flowchart
        elif button in ("reset", "flowchart"):
            interpreter.reset()

        # convert variables to be readable
        variables = []
        for name, value in runtime.variables.items():
            variables.append(f"{name} = {value}")

        # convert output to be readable
        output = []
        for value in runtime.output:
            output.append(str(value))

        # disable the timer if the program isn't running
        timer_disabled = runtime.status != RuntimeStatus.RUNNING

        # change the text on the pause button when paused
        pause_label = "Pause"
        if runtime.status == RuntimeStatus.PAUSED:
            pause_label = "Resume"
            
        current_stylesheet = stylesheet.copy() # create a copy of stylesheet so we dont modify original.
        if runtime.current_node is not None: # if runtime is currently on a node 
            current_stylesheet.append({
                "selector": f'node[id = "{runtime.current_node}"]',
                "style": {
                    "border-color": "#ffffff",
                    "border-width": 5,
                    "background-color": "#505050",
                    },
                })
            
        return (
            "\n".join(variables),
            "\n".join(output),
            runtime.error or "",
            runtime.status.value.capitalize(),
            timer_disabled,
            pause_label,
            current_stylesheet,
        )