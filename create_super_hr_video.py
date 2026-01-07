#!/usr/bin/env python3
"""
Super HR Promotional Video Generator
Creates a short promotional video showcasing AI-Applicant for HR professionals
"""

from moviepy import (
    ColorClip, TextClip, CompositeVideoClip,
    concatenate_videoclips
)

# Video configuration
VIDEO_WIDTH = 1920
VIDEO_HEIGHT = 1080
FPS = 30
DURATION_PER_SCENE = 3  # seconds

def create_text_scene(text, duration, bg_color, text_color='white', fontsize=80, position='center'):
    """Create a scene with text on a colored background"""
    # Create background
    background = ColorClip(
        size=(VIDEO_WIDTH, VIDEO_HEIGHT),
        color=bg_color,
        duration=duration
    )

    # Create text
    txt_clip = TextClip(
        text=text,
        font_size=fontsize,
        color=text_color,
        size=(VIDEO_WIDTH - 200, None),
        method='caption',
        text_align='center',
        horizontal_align='center',
        vertical_align='center',
        duration=duration
    ).with_position(position)

    # Combine background and text
    video = CompositeVideoClip([background, txt_clip])

    return video

def create_super_hr_video():
    """Create the Super HR promotional video"""
    print("🎬 Creating Super HR Video...")

    # Define color scheme (professional blue gradient)
    COLORS = {
        'blue': (41, 128, 185),      # Professional blue
        'dark_blue': (26, 82, 118),  # Dark blue
        'green': (39, 174, 96),      # Success green
        'purple': (142, 68, 173),    # Tech purple
        'white': (255, 255, 255)     # White
    }

    scenes = []

    # Scene 1: Title
    print("Creating Scene 1: Title...")
    scene1 = create_text_scene(
        "AI-Applicant\nfor Super HR",
        DURATION_PER_SCENE,
        COLORS['blue'],
        fontsize=100
    )
    scenes.append(scene1)

    # Scene 2: Problem Statement
    print("Creating Scene 2: Problem...")
    scene2 = create_text_scene(
        "Drowning in\nJob Applications?",
        DURATION_PER_SCENE,
        COLORS['dark_blue'],
        fontsize=90
    )
    scenes.append(scene2)

    # Scene 3: Solution
    print("Creating Scene 3: Solution...")
    scene3 = create_text_scene(
        "Let AI Handle\nthe Heavy Lifting",
        DURATION_PER_SCENE,
        COLORS['purple'],
        fontsize=85
    )
    scenes.append(scene3)

    # Scene 4: Feature 1
    print("Creating Scene 4: Feature 1...")
    scene4 = create_text_scene(
        "✓ Automated Screening\n✓ Smart Matching\n✓ Instant Analysis",
        DURATION_PER_SCENE + 1,
        COLORS['blue'],
        fontsize=70
    )
    scenes.append(scene4)

    # Scene 5: Feature 2
    print("Creating Scene 5: Feature 2...")
    scene5 = create_text_scene(
        "Save Time.\nFind Talent.\nHire Smarter.",
        DURATION_PER_SCENE,
        COLORS['green'],
        fontsize=80
    )
    scenes.append(scene5)

    # Scene 6: Call to Action
    print("Creating Scene 6: Call to Action...")
    scene6 = create_text_scene(
        "AI-Applicant\nYour Smart Hiring Partner",
        DURATION_PER_SCENE + 1,
        COLORS['purple'],
        fontsize=85
    )
    scenes.append(scene6)

    # Concatenate all scenes
    print("Combining scenes...")
    final_video = concatenate_videoclips(scenes, method="compose")

    # Output filename
    output_file = "super_hr_promo.mp4"

    # Write video file
    print(f"Rendering video to {output_file}...")
    final_video.write_videofile(
        output_file,
        fps=FPS,
        codec='libx264',
        audio=False,
        preset='medium',
        threads=4
    )

    print(f"✅ Video created successfully: {output_file}")
    print(f"   Duration: {final_video.duration:.1f} seconds")
    print(f"   Resolution: {VIDEO_WIDTH}x{VIDEO_HEIGHT}")

    # Cleanup
    final_video.close()
    for scene in scenes:
        scene.close()

    return output_file

if __name__ == "__main__":
    create_super_hr_video()
