#!/bin/bash

WALLPAPER_DIR="$HOME/Pictures/wallpapers/downloaded_images"
STATE_FILE="$HOME/.green"

# Get list of images in sorted order
IMAGES=($(find "$WALLPAPER_DIR" -type f \( -iname '*.jpg' -o -iname '*.png' \) | sort))

TOTAL=${#IMAGES[@]}
if [ $TOTAL -eq 0 ]; then
    echo "No images found in $WALLPAPER_DIR"
    exit 1
fi

# Read last index from state file, or start at 0
if [ -f "$STATE_FILE" ]; then
    INDEX=$(cat "$STATE_FILE")
else
    INDEX=0
fi

# Reset index if out of range
if [ "$INDEX" -ge "$TOTAL" ]; then
    INDEX=0
fi

IMG="${IMAGES[$INDEX]}"

# Set wallpaper
gsettings set org.gnome.desktop.background picture-uri "file://$IMG"
gsettings set org.gnome.desktop.background picture-uri-dark "file://$IMG"

# Save next index
NEXT_INDEX=$(( (INDEX + 1) % TOTAL ))
echo "$NEXT_INDEX" > "$STATE_FILE"

echo "Wallpaper changed to: $IMG"
