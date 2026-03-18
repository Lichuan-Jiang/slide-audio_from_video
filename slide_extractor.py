import os
import threading
import cv2
import numpy as np
import customtkinter as ctk
from tkinter import filedialog, messagebox
from moviepy import VideoFileClip

# Initialize CustomTkinter appearance
ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue") #could be changed accordingly, doesn't affect function

class SlideExtractorApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Slide & Audio Extractor")
        self.geometry("550x350")
        self.resizable(False, False)

        self.input_file = ""
        self.output_dir = ""

        self.create_widgets()

    def create_widgets(self):

        self.canvas = ctk.CTkCanvas(self, width=50, height=50, bg="#252525", highlightthickness=0)
        self.canvas.pack(pady=5)
        self.canvas.create_oval(10, 10, 40, 30, outline="#3bd0b7", width=3) # a simple Logo

        # Title
        self.title_label = ctk.CTkLabel(self, text="Slide & Audio Extractor", font=ctk.CTkFont(size=20, weight="bold"))
        self.title_label.pack(pady=20)

        # Input File Selection
        self.input_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.input_frame.pack(fill="x", padx=30, pady=10)
        self.btn_input = ctk.CTkButton(self.input_frame, text="Select MP4", command=self.select_input_file, width=120)
        self.btn_input.pack(side="left")
        self.lbl_input = ctk.CTkLabel(self.input_frame, text="No file selected...", text_color="gray")
        self.lbl_input.pack(side="left", padx=15)

        # Output Folder Selection
        self.output_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.output_frame.pack(fill="x", padx=30, pady=10)
        self.btn_output = ctk.CTkButton(self.output_frame, text="Select Output", command=self.select_output_dir, width=120)
        self.btn_output.pack(side="left")
        self.lbl_output = ctk.CTkLabel(self.output_frame, text="No folder selected...", text_color="gray")
        self.lbl_output.pack(side="left", padx=15)

        # Start Button
        self.btn_start = ctk.CTkButton(self, text="Start Processing", command=self.start_processing_thread, height=40)
        self.btn_start.pack(pady=20)

        # Status Label
        self.lbl_status = ctk.CTkLabel(self, text="Ready.", font=ctk.CTkFont(size=14))
        self.lbl_status.pack(pady=10)

    def select_input_file(self):
        file_path = filedialog.askopenfilename(filetypes=[("MP4 Video", "*.mp4")])
        if file_path:
            self.input_file = file_path
            self.lbl_input.configure(text=os.path.basename(file_path), text_color="white")

    def select_output_dir(self):
        dir_path = filedialog.askdirectory()
        if dir_path:
            self.output_dir = dir_path
            self.lbl_output.configure(text=dir_path, text_color="white")

    def start_processing_thread(self):
        if not self.input_file or not self.output_dir:
            messagebox.showwarning("Missing Information", "Please select both an input file and an output folder.")
            return

        # Disable buttons while processing
        self.btn_input.configure(state="disabled")
        self.btn_output.configure(state="disabled")
        self.btn_start.configure(state="disabled")
        
        # Start background thread
        processing_thread = threading.Thread(target=self.process_video)
        processing_thread.daemon = True
        processing_thread.start()

    def update_status(self, message):
        # Thread-safe GUI update
        self.after(0, lambda: self.lbl_status.configure(text=message))

    def process_video(self):
        try:
            self.update_status("Step 1/2: Extracting Audio...")
            self.extract_audio()

            self.update_status("Step 2/2: Detecting and Extracting Slides...")
            self.extract_slides()

            self.update_status("Processing Complete! Check the output folder.")
            self.after(0, lambda: messagebox.showinfo("Success", "Video processed successfully!"))

        except Exception as e:
            self.update_status(f"Error occurred!")
            self.after(0, lambda: messagebox.showerror("Error", str(e)))
        finally:
            # Re-enable buttons
            self.after(0, lambda: self.btn_input.configure(state="normal"))
            self.after(0, lambda: self.btn_output.configure(state="normal"))
            self.after(0, lambda: self.btn_start.configure(state="normal"))

    def extract_audio(self):
        video = VideoFileClip(self.input_file)
        audio_path = os.path.join(self.output_dir, "extracted_audio.mp3")
        # Write audio without logging to terminal
        video.audio.write_audiofile(audio_path, logger=None)
        video.close()

    def extract_slides(self):
        cap = cv2.VideoCapture(self.input_file)
        fps = cap.get(cv2.CAP_PROP_FPS)
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        
        # Process roughly 1 frame per second to heavily speed up analysis
        frame_skip = int(fps) if fps > 0 else 30 
        
        slide_count = 1
        prev_gray = None
        
        # Threshold constants
        DIFF_THRESHOLD = 30 # Pixel intensity difference (0-255)
        PERCENTAGE_CHANGE_THRESHOLD = 10.0 # Minimum % of pixels changed to trigger new slide

        current_frame_pos = 0

        while True:
            cap.set(cv2.CAP_PROP_POS_FRAMES, current_frame_pos)
            ret, frame = cap.read()
            
            if not ret:
                break # End of video

            # Convert to grayscale and blur to remove compression artifacts
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            gray = cv2.GaussianBlur(gray, (5, 5), 0)

            if prev_gray is None:
                # Always save the very first frame
                self.save_slide(frame, slide_count)
                prev_gray = gray
                slide_count += 1
            else:
                # Compare current frame with the last SAVED slide
                diff = cv2.absdiff(prev_gray, gray)
                _, thresh = cv2.threshold(diff, DIFF_THRESHOLD, 255, cv2.THRESH_BINARY)
                
                # Calculate percentage of pixels that changed
                change_percentage = (np.count_nonzero(thresh) / thresh.size) * 100

                if change_percentage > PERCENTAGE_CHANGE_THRESHOLD:
                    self.save_slide(frame, slide_count)
                    prev_gray = gray
                    slide_count += 1

            # Update status text
            progress_pct = int((current_frame_pos / total_frames) * 100)
            self.update_status(f"Step 2/2: Extracting Slides... ({progress_pct}% done)")

            current_frame_pos += frame_skip

        cap.release()

    def save_slide(self, frame, count):
        filename = f"slide_{count:03d}.png"
        filepath = os.path.join(self.output_dir, filename)
        cv2.imwrite(filepath, frame)

if __name__ == "__main__":
    app = SlideExtractorApp()
    app.mainloop()