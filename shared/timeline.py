from datetime import datetime


def add_event(case_file, actor, event):

    case_file.timeline.append(
        {
            "time": datetime.now().strftime("%H:%M:%S"),
            "actor": actor,
            "event": event
        }
    )

    return case_file