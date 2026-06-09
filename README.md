<p align="center">
  <img src="assets/banner.png" alt="PixelForge Banner" width="100%"/>
</p>

<h1 align="center">🔥 PixelForge — DSP Photo Editor</h1>

<p align="center">
  <strong>A real-time photo editor built from scratch using Digital Signal Processing principles.</strong><br/>
  <em>No OpenCV filters. No magic APIs. Just pure NumPy convolution math.</em>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/python-3.8+-blue?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.8+"/>
  <img src="https://img.shields.io/badge/numpy-math%20engine-013243?style=for-the-badge&logo=numpy&logoColor=white" alt="NumPy"/>
  <img src="https://img.shields.io/badge/tkinter-GUI-orange?style=for-the-badge" alt="Tkinter"/>
  <img src="https://img.shields.io/badge/opencv-image%20I/O-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white" alt="OpenCV"/>
  <img src="https://img.shields.io/badge/license-MIT-green?style=for-the-badge" alt="License"/>
</p>

<p align="center">
  <a href="#-features">Features</a> •
  <a href="#-architecture">Architecture</a> •
  <a href="#-the-dsp-math">The Math</a> •
  <a href="#-installation">Installation</a> •
  <a href="#-usage">Usage</a> •
  <a href="#-project-structure">Structure</a> •
  <a href="#-testing">Testing</a>
</p>

---

## 📸 Preview

<p align="center">
  <img src="assets/editor_screenshot.png" alt="PixelForge Editor Interface" width="85%"/>
</p>

<p align="center"><em>The PixelForge editor — dark-themed, minimal, and responsive.</em></p>

---

## ✨ Features

| Category | Feature | Description |
|:--------:|:--------|:------------|
| 🔪 | **Sharpen** | Adaptive sharpening via custom convolution kernels with real-time intensity control |
| 🌫️ | **Gaussian Blur** | Mathematically accurate Gaussian smoothing with dynamic σ and kernel size |
| 📦 | **Box Blur** | Uniform averaging filter with variable kernel size |
| 🔲 | **Edge Detection** | Laplacian-based edge detection with adjustable sensitivity |
| 🔄 | **Invert / Negative** | Pixel-level color inversion via complement operation |
| 🩶 | **Grayscale** | ITU-R BT.601 luma-weighted conversion (not naive averaging) |
| ⬛ | **Binary Threshold** | Binarization with configurable threshold level |
| ↶↷ | **Undo / Redo** | Full edit history stack (up to 20 states) |
| ⚡ | **Real-time Preview** | Debounced async processing — sliders update the preview live |
| 💾 | **Save / Export** | Export processed images as PNG or JPEG |

---

## 🎨 Filter Gallery

<p align="center">
  <img src="assets/filter_showcase.png" alt="Filter Showcase" width="85%"/>
</p>

<p align="center"><em>From left to right: Original, Gaussian Blur, Sharpen, Edge Detection, Grayscale, Negative</em></p>

---

## 🏗️ Architecture

PixelForge follows a clean **MVC-inspired architecture** with strict separation between DSP processing logic and the GUI layer.

```mermaid
graph TB
    subgraph "🖥️ Entry Point"
        MAIN["main.py<br/><i>Application Bootstrap</i>"]
    end

    subgraph "🧠 Core — DSP Engine"
        CONV["convolution.py<br/><i>2D Convolution Engine</i>"]
        KERN["kernels.py<br/><i>Kernel Generator</i>"]
        POPS["point_ops.py<br/><i>Point Operations</i>"]
    end

    subgraph "🎨 GUI Layer"
        APP["app.py<br/><i>Controller / State Machine</i>"]
        UTILS["utils.py<br/><i>Image I/O & Conversion</i>"]

        subgraph "📐 Views"
            START["start_view.py<br/><i>Landing Screen</i>"]
            EDITOR["editor_view.py<br/><i>Editor Canvas</i>"]
        end

        subgraph "🧩 Components"
            NAV["navigation_bar.py<br/><i>Top Toolbar</i>"]
            TOOL["tool_panel.py<br/><i>Expandable Panel</i>"]
            SHARP["sharpness_panel.py<br/><i>Slider Controls</i>"]
            FILT["filters_panel.py<br/><i>Filter Buttons</i>"]
        end
    end

    MAIN --> APP
    APP --> START
    APP --> EDITOR
    APP --> CONV
    APP --> KERN
    APP --> POPS
    APP --> UTILS
    EDITOR --> NAV
    EDITOR --> TOOL
    TOOL --> SHARP
    TOOL --> FILT
    CONV --> KERN

    style MAIN fill:#0d7377,stroke:#0a5c5f,color:#fff
    style APP fill:#d97706,stroke:#b45309,color:#fff
    style CONV fill:#7c3aed,stroke:#5b21b6,color:#fff
    style KERN fill:#7c3aed,stroke:#5b21b6,color:#fff
    style POPS fill:#7c3aed,stroke:#5b21b6,color:#fff
```

### Data Flow

```mermaid
sequenceDiagram
    participant U as 👤 User
    participant GUI as 🎨 GUI Layer
    participant CTL as 🎛️ Controller
    participant DSP as 🧠 DSP Engine
    participant FS as 💾 File System

    U->>GUI: Opens application
    GUI->>CTL: show_start_screen()
    U->>GUI: Clicks "+" to open image
    GUI->>CTL: load_image_action()
    CTL->>FS: cv2.imread(path)
    FS-->>CTL: Raw pixel array (BGR)
    CTL->>CTL: BGR → RGB conversion
    CTL->>GUI: show_editor_screen()
    GUI-->>U: Displays image on canvas

    Note over U,DSP: Real-time Slider Interaction

    U->>GUI: Drags "Sharpen" slider to 7
    GUI->>CTL: on_sharpen_change(7)
    CTL->>CTL: Debounce (100ms)
    CTL->>DSP: get_sharpen_kernel(0.7)
    DSP-->>CTL: 3×3 kernel matrix
    CTL->>DSP: apply_convolution(image, kernel)
    DSP->>DSP: Pad → Slide Windows → Multiply → Sum
    DSP-->>CTL: Processed image array
    CTL->>CTL: Save to history stack
    CTL->>GUI: update_image()
    GUI-->>U: Live preview updates

    U->>GUI: Clicks "Save"
    CTL->>FS: cv2.imwrite(path)
    FS-->>U: 💾 Image saved!
```

---

## 🧮 The DSP Math

This project implements image filtering **from first principles** using 2D discrete convolution. Here's what's actually happening under the hood.

### 2D Convolution

The core operation. For each pixel `(x, y)` and a kernel `K` of size `(2a+1) × (2b+1)`:

```
                    a     b
Output(x, y) =    Σ     Σ    K(i, j) · Image(x+i, y+j)
                  i=-a  j=-b
```

This is implemented using **NumPy's sliding window view** for vectorized, cache-friendly computation — no nested Python loops.

```mermaid
graph LR
    subgraph "Input Image"
        A["Padded Image<br/>(reflect mode)"]
    end

    subgraph "Sliding Window"
        B["Extract (kh × kw)<br/>window at each pixel"]
    end

    subgraph "Kernel"
        C["K =<br/>[0, -1, 0]<br/>[-1, 5, -1]<br/>[0, -1, 0]"]
    end

    subgraph "Output"
        D["Element-wise multiply<br/>& sum → output pixel"]
    end

    A --> B
    B --> D
    C --> D

    style A fill:#1a1a2e,stroke:#16213e,color:#e94560
    style B fill:#16213e,stroke:#0f3460,color:#e94560
    style C fill:#0f3460,stroke:#533483,color:#e94560
    style D fill:#533483,stroke:#e94560,color:#fff
```

### Kernel Reference

| Kernel | Matrix | Effect |
|--------|--------|--------|
| **Box Blur 3×3** | `1/9 × [[1,1,1],[1,1,1],[1,1,1]]` | Uniform smoothing — averages neighboring pixels |
| **Gaussian** | `G(x,y) = (1/2πσ²) · e^(-(x²+y²)/2σ²)` | Weighted smoothing — center pixels contribute more |
| **Sharpen** | `[[0,-α,0],[-α,1+4α,-α],[0,-α,0]]` | Enhances edges by amplifying the center vs. neighbors |
| **Edge Detect** | `[[-α,-α,-α],[-α,1+8α,-α],[-α,-α,-α]]` | Laplacian operator — detects intensity discontinuities |

> **α** = adjustable intensity parameter (0.0 – 1.0), controlled via slider

### Point Operations

Unlike convolution (neighborhood operations), **point operations** transform each pixel independently:

```mermaid
graph LR
    subgraph "Point Operations"
        direction TB
        NEG["🔄 Negative<br/>out = 255 − pixel"]
        GRAY["🩶 Grayscale<br/>L = 0.299R + 0.587G + 0.114B"]
        BRI["☀️ Brightness<br/>out = pixel + factor"]
        THR["⬛ Threshold<br/>out = (L > T) ? 255 : 0"]
    end

    style NEG fill:#7c3aed,stroke:#5b21b6,color:#fff
    style GRAY fill:#6366f1,stroke:#4f46e5,color:#fff
    style BRI fill:#0ea5e9,stroke:#0284c7,color:#fff
    style THR fill:#14b8a6,stroke:#0d9488,color:#fff
```

| Operation | Formula | Notes |
|-----------|---------|-------|
| **Negative** | `O(x,y) = 255 - I(x,y)` | Complement of each pixel intensity |
| **Grayscale** | `L = 0.299R + 0.587G + 0.114B` | ITU-R BT.601 luma standard (perceptual weighting) |
| **Brightness** | `O(x,y) = clip(I(x,y) + β, 0, 255)` | Additive brightness shift with clamping |
| **Threshold** | `O(x,y) = L(x,y) > T ? 255 : 0` | Binary binarization at threshold T |

---

## 🚀 Installation

### Prerequisites

- **Python 3.8+** — [Download here](https://www.python.org/downloads/)
- **pip** — comes bundled with Python

### Steps

```bash
# 1. Clone the repository
git clone https://github.com/YOUR_USERNAME/pixelforge-dsp.git
cd pixelforge-dsp

# 2. (Optional) Create a virtual environment
python -m venv venv
source venv/bin/activate        # Linux / macOS
venv\Scripts\activate           # Windows

# 3. Install dependencies
pip install -r requirements.txt
```

### Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| `numpy` | latest | Matrix operations & convolution math |
| `opencv-python` | latest | Image file I/O (read/write) |
| `pillow` | latest | PIL ↔ Tkinter image conversion |

> **Note:** `tkinter` is included with standard Python installations. No additional install needed.

---

## 🎮 Usage

### Launch the Editor

```bash
python main.py
```

### Workflow

```mermaid
flowchart LR
    A["🚀 Launch"] --> B["➕ Open Image"]
    B --> C["🎛️ Apply Filters"]
    C --> D{"Happy?"}
    D -->|"Nope"| E["↶ Undo"]
    E --> C
    D -->|"Yes!"| F["💾 Save"]
    D -->|"Start Over"| G["🔄 Reset"]
    G --> C

    style A fill:#0d7377,stroke:#0a5c5f,color:#fff
    style B fill:#d97706,stroke:#b45309,color:#fff
    style C fill:#7c3aed,stroke:#5b21b6,color:#fff
    style D fill:#e94560,stroke:#c1374d,color:#fff
    style F fill:#10b981,stroke:#059669,color:#fff
    style E fill:#6366f1,stroke:#4f46e5,color:#fff
    style G fill:#f59e0b,stroke:#d97706,color:#fff
```

### Controls

| Control | Action |
|---------|--------|
| **➕ Button** | Open an image file (JPG, PNG, BMP) |
| **💾 Save** | Export current image to disk |
| **🔄 Reset** | Revert to original image |
| **↶ Undo** | Step back in edit history |
| **↷ Redo** | Step forward in edit history |
| **✨ Sharpness** | Opens the convolution slider panel |
| **🎨 Filters** | Opens the point operation filter buttons |
| **Sliders** | Drag to adjust Sharpen / Blur / Box Blur / Edge Detection in real-time |

---

## 📁 Project Structure

```
pixelforge-dsp/
│
├── main.py                          # 🚀 Entry point — boots Tkinter root
├── requirements.txt                 # 📦 Python dependencies
├── test_dsp.py                      # 🧪 DSP core verification tests
├── README.md                        # 📖 You are here!
│
├── core/                            # 🧠 DSP ENGINE (pure math, no GUI)
│   ├── __init__.py
│   ├── convolution.py               #    2D convolution via sliding windows
│   ├── kernels.py                   #    Kernel generators (blur, sharpen, edge)
│   └── point_ops.py                 #    Point operations (negative, grayscale, etc.)
│
├── gui/                             # 🎨 GUI LAYER (Tkinter)
│   ├── __init__.py
│   ├── app.py                       #    Main controller / state machine
│   ├── utils.py                     #    Image I/O & format conversion helpers
│   │
│   ├── views/                       #    📐 Full-screen view layouts
│   │   ├── __init__.py
│   │   ├── start_view.py            #       Landing screen with "+" button
│   │   └── editor_view.py           #       Main editor with canvas + panels
│   │
│   └── components/                  #    🧩 Reusable UI components
│       ├── __init__.py
│       ├── navigation_bar.py        #       Top toolbar (save, reset, undo/redo)
│       ├── tool_panel.py            #       Bottom expandable tool switcher
│       │
│       └── panels/                  #       Expandable sub-panels
│           ├── __init__.py
│           ├── sharpness_panel.py   #          Convolution sliders
│           └── filters_panel.py     #          Point operation buttons
│
└── assets/                          # 🖼️ README images & assets
    ├── banner.png
    ├── editor_screenshot.png
    └── filter_showcase.png
```

---

## 🧪 Testing

Run the DSP core verification suite:

```bash
python test_dsp.py
```

### What it Tests

| Test | Validates |
|------|-----------|
| **Negative** | Output shape & dtype match input; color inversion correctness |
| **Box Blur** | Convolution output dimensions preserved; uint8 dtype maintained |
| **Sharpen** | Kernel application produces valid output; no array overflow |

```
$ python test_dsp.py
Testing DSP Core...
1. Testing Negative...
   Negative OK
2. Testing Box Blur Convolution...
   Blur OK
3. Testing Sharpen Convolution...
   Sharpen OK
DSP Core Verification Successful!
```

---

## 🧬 Component Relationship Map

```mermaid
classDiagram
    class PhotoEditorApp {
        -original_image: ndarray
        -current_image: ndarray
        -history: List~ndarray~
        -history_index: int
        -executor: ThreadPoolExecutor
        +load_image_action()
        +save_image_action()
        +reset_image()
        +undo()
        +redo()
        +on_sharpen_change(val)
        +on_blur_change(val)
        +on_box_blur_change(val)
        +on_edge_change(val)
        +apply_filter(name)
    }

    class StartView {
        -on_open_click: Callable
    }

    class EditorView {
        -canvas: tk.Canvas
        -nav_bar: NavigationBar
        -tool_panel: ToolPanel
        +update_image(array)
        +update_history_buttons()
    }

    class NavigationBar {
        -save_btn: Button
        -reset_btn: Button
        -undo_btn: Button
        -redo_btn: Button
        +update_history_buttons(idx, len)
        +update_status(text)
    }

    class ToolPanel {
        -current_panel: Frame
        -active_button: str
        +toggle_sharpness_panel()
        +toggle_filters_panel()
    }

    class SharpnessPanel {
        +create_slider(label, cmd, from, to)
    }

    class FiltersPanel {
        -filters: List
    }

    class convolve_2d {
        <<function>>
        +convolve_2d(image, kernel) ndarray
        +apply_convolution(image, kernel) ndarray
    }

    class kernels {
        <<module>>
        +get_box_blur_kernel(size) ndarray
        +get_gaussian_kernel(size, sigma) ndarray
        +get_sharpen_kernel(intensity) ndarray
        +get_edge_detection_kernel(intensity) ndarray
    }

    class point_ops {
        <<module>>
        +negative(image) ndarray
        +to_grayscale(image) ndarray
        +adjust_brightness(image, factor) ndarray
        +binary_threshold(image, threshold) ndarray
    }

    PhotoEditorApp --> StartView : creates
    PhotoEditorApp --> EditorView : creates
    PhotoEditorApp --> convolve_2d : uses
    PhotoEditorApp --> kernels : uses
    PhotoEditorApp --> point_ops : uses
    EditorView *-- NavigationBar
    EditorView *-- ToolPanel
    ToolPanel --> SharpnessPanel : toggles
    ToolPanel --> FiltersPanel : toggles
    convolve_2d --> kernels : receives kernels
```

---

## ⚙️ Technical Deep Dive

### Why Sliding Window Convolution?

Traditional nested-loop convolution is `O(H × W × K²)` with Python's interpreter overhead. PixelForge uses **`numpy.lib.stride_tricks.sliding_window_view`** to:

1. **Create a virtual view** of all `K×K` neighborhoods simultaneously (zero-copy)
2. **Vectorize** the element-wise multiply-and-sum across all pixels at once
3. **Leverage** NumPy's C/BLAS backend for near-native performance

```python
# Instead of this (slow) 🐢:
for x in range(H):
    for y in range(W):
        for i in range(K):
            for j in range(K):
                output[x,y] += kernel[i,j] * image[x+i, y+j]

# We do this (fast) 🚀:
windows = sliding_window_view(padded, (kh, kw))
output = np.sum(windows * kernel, axis=(2, 3))
```

### Edge Handling

Edges are handled via **reflection padding** (`np.pad(..., mode='reflect')`), which mirrors pixel values at boundaries — avoiding dark borders or wrap-around artifacts.

### Async Processing Pipeline

```mermaid
flowchart TB
    SLIDER["🎚️ Slider Event"] --> DEBOUNCE["⏱️ Debounce<br/>(100ms cooldown)"]
    DEBOUNCE --> THREAD["🧵 Background Thread<br/>(ThreadPoolExecutor)"]
    THREAD --> DSP["🧠 DSP Processing<br/>(convolution on worker)"]
    DSP --> MAIN["📺 Main Thread<br/>(root.after callback)"]
    MAIN --> CANVAS["🖼️ Canvas Update"]
    MAIN --> HISTORY["📚 History Stack"]

    style SLIDER fill:#7c3aed,stroke:#5b21b6,color:#fff
    style DEBOUNCE fill:#f59e0b,stroke:#d97706,color:#fff
    style THREAD fill:#0ea5e9,stroke:#0284c7,color:#fff
    style DSP fill:#e94560,stroke:#c1374d,color:#fff
    style MAIN fill:#10b981,stroke:#059669,color:#fff
    style CANVAS fill:#6366f1,stroke:#4f46e5,color:#fff
    style HISTORY fill:#14b8a6,stroke:#0d9488,color:#fff
```

This ensures the GUI **never freezes** during heavy convolution operations — the UI thread remains responsive while DSP math runs in the background.

---

## 🛣️ Roadmap

- [ ] 🎚️ Brightness & Contrast sliders
- [ ] 📊 Live histogram display
- [ ] 🖱️ Region-of-interest (ROI) selective filtering
- [ ] 🔍 Zoom & pan controls
- [ ] 📐 Image rotation & cropping
- [ ] 🎭 Custom kernel editor (draw your own kernel!)
- [ ] 📋 Batch processing mode

---

## 🤝 Contributing

Contributions are welcome! Here's how:

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feature/amazing-filter`)
3. **Commit** your changes (`git commit -m 'Add amazing filter'`)
4. **Push** to your branch (`git push origin feature/amazing-filter`)
5. **Open** a Pull Request

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

<p align="center">
  <strong>Built with ❤️ and pure math</strong><br/>
  <em>No black-box filters. Every pixel transformation is transparent and explainable.</em>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Made%20with-Python-blue?style=flat-square&logo=python&logoColor=white" alt="Made with Python"/>
  <img src="https://img.shields.io/badge/DSP-From%20Scratch-purple?style=flat-square" alt="DSP From Scratch"/>
  <img src="https://img.shields.io/badge/GUI-Tkinter-orange?style=flat-square" alt="Tkinter"/>
</p>
