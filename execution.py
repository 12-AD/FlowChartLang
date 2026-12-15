from dash import Input, Output, State, ctx, no_update

from runtime import RuntimeStatus
from stylesheet import stylesheet


def register_execution_callbacks(app, interpreter):
    # remember whether to resume or not after recieving input
    resume_after_input = False
    @app.callback(
        Output("variables-display", "children"),
        Output("output-display", "children"),
        Output("error-display", "children"),
        Output("runtime-status", "children"),
        Output("execution-timer", "disabled"),
        Output("pause", "children"),
        Output("flowchart", "stylesheet"),
        Output("input-modal", "is_open"),
        Output("input-prompt", "children"),
        Output("input-error", "children"),
        Output("input-value", "value"),
        State("input-value", "value"),
        Input("run", "n_clicks"),
        Input("pause", "n_clicks"),
        Input("step", "n_clicks"),
        Input("step-back", "n_clicks"),
        Input("stop", "n_clicks"),
        Input("reset", "n_clicks"),
        Input("execution-timer", "n_intervals"),
        Input("flowchart", "elements"),
        Input("submit-input", "n_clicks"),
        Input("cancel-input", "n_clicks"),
        prevent_initial_call=True,
    )
    def update_execution(input_text, *args):
        nonlocal resume_after_input # nonlocal will allow the callback to change this variable despite being defined in the function surrounding it.
        button = ctx.triggered_id  # get what triggered the callback
        runtime = interpreter.runtime
        # check if input popup is open
        was_waiting = runtime.status == RuntimeStatus.WAITING_INPUT
        input_error = ""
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
                resume_after_input = True
                interpreter.step()

        # execute one step and pause
        elif button == "step":
            resume_after_input = False

            if runtime.status == RuntimeStatus.IDLE:
                interpreter.start()
            elif runtime.status == RuntimeStatus.PAUSED:
                interpreter.resume()

            interpreter.step()
            interpreter.pause()
        # submit the input and dispolay an error if the value is invalid
        elif button == "submit-input":
            try:
                interpreter.provide_input(input_text, resume_after_input)
            except ValueError as error:
                input_error = str(error)

        elif button == "cancel-input":
            interpreter.stop()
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
        # open the input popup only when input needed
        waiting_for_input = runtime.status == RuntimeStatus.WAITING_INPUT

        input_prompt = ""
        input_value_update = no_update

        if waiting_for_input:
            node = interpreter.flowchart.get_node(runtime.current_node)
            input_prompt = f"Enter a value for {node.expression}"

            # clear the previous value when opening up a popup
            if not was_waiting:
                input_value_update = ""
        return (
        "\n".join(variables),
        "\n".join(output),
        runtime.error or "",
        runtime.status.value.capitalize(),
        timer_disabled,
        pause_label,
        current_stylesheet,
        waiting_for_input,
        input_prompt,
        input_error,
        input_value_update,
        )