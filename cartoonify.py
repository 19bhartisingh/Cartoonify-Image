import cv2
import matplotlib.pyplot as plt


def cartoonify_image(image_path):
    """
    Takes an image path, applies cartoonify effect,
    returns cartoonified image (as numpy array).
    """
    original_image = cv2.imread(image_path)
    if original_image is None:
        raise ValueError("Cannot find image. Please choose a valid file.")

    # Convert to RGB
    original_image = cv2.cvtColor(original_image, cv2.COLOR_BGR2RGB)

    # Grayscale + smoothing
    gray = cv2.cvtColor(original_image, cv2.COLOR_RGB2GRAY)
    smooth_gray = cv2.medianBlur(gray, 5)

    # Edges
    edges = cv2.adaptiveThreshold(
        smooth_gray, 255,
        cv2.ADAPTIVE_THRESH_MEAN_C,
        cv2.THRESH_BINARY, 9, 9
    )

    # Color filtering
    color = cv2.bilateralFilter(original_image, 9, 300, 300)

    # Cartoon effect
    cartoon = cv2.bitwise_and(color, color, mask=edges)

    return cartoon, [original_image, gray, smooth_gray, edges, color, cartoon]


def show_results(images):
    """Displays transformation stages using matplotlib."""
    titles = ["Original", "Gray", "Smooth Gray", "Edges", "Filtered", "Cartoon"]

    fig, axes = plt.subplots(3, 2, figsize=(10, 8))
    for i, ax in enumerate(axes.flat):
        ax.imshow(images[i], cmap="gray" if i in [1, 2, 3] else None)
        ax.set_title(titles[i])
        ax.axis("off")

    plt.show()
