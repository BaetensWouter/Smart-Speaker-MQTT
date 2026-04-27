# Checkpoint 3 Code for Smart Speaker

def smart_speaker_action(action):
    if action == "play music":
        print("Playing music...")
    elif action == "stop music":
        print("Stopping music...")
    elif action == "set alarm":
        print("Setting an alarm...")
    else:
        print("Action not recognized.")

# Example usage
smart_speaker_action("play music")
smart_speaker_action("stop music")
smart_speaker_action("set alarm")
smart_speaker_action("unknown action")
