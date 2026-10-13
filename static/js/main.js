/**
 * Smart Resume Analyzer - Client Side Interactions
 * SkillOrbit AI Capstone Project
 */

document.addEventListener('DOMContentLoaded', () => {
    const dropZone = document.getElementById('dropZone');
    const fileInput = document.getElementById('resumeFileInput');
    const promptDisplay = document.getElementById('dropzonePrompt');
    const selectedDisplay = document.getElementById('fileSelectedDisplay');
    const fileNameSpan = document.getElementById('selectedFileName');
    const fileSizeSpan = document.getElementById('selectedFileSize');
    const removeBtn = document.getElementById('removeFileBtn');
    const uploadForm = document.getElementById('resumeUploadForm');
    const submitBtn = document.getElementById('submitBtn');
    const submitSpinner = document.getElementById('submitSpinner');

    if (dropZone && fileInput) {
        // Drag over / enter
        ['dragenter', 'dragover'].forEach(eventName => {
            dropZone.addEventListener(eventName, (e) => {
                e.preventDefault();
                e.stopPropagation();
                dropZone.classList.add('dragover');
            });
        });

        // Drag leave / drop
        ['dragleave', 'drop'].forEach(eventName => {
            dropZone.addEventListener(eventName, (e) => {
                e.preventDefault();
                e.stopPropagation();
                dropZone.classList.remove('dragover');
            });
        });

        // Handle drop event
        dropZone.addEventListener('drop', (e) => {
            const files = e.dataTransfer.files;
            if (files && files.length > 0) {
                fileInput.files = files;
                updateFileDisplay(files[0]);
            }
        });

        // File input changed via browse
        fileInput.addEventListener('change', () => {
            if (fileInput.files && fileInput.files.length > 0) {
                updateFileDisplay(fileInput.files[0]);
            }
        });

        // Remove selected file
        if (removeBtn) {
            removeBtn.addEventListener('click', (e) => {
                e.stopPropagation();
                fileInput.value = '';
                promptDisplay.classList.remove('d-none');
                selectedDisplay.classList.add('d-none');
            });
        }
    }

    function updateFileDisplay(file) {
        if (!file) return;
        const validExtensions = ['pdf', 'docx'];
        const fileExt = file.name.split('.').pop().toLowerCase();

        if (!validExtensions.includes(fileExt)) {
            alert('Please select a valid PDF (.pdf) or Word document (.docx).');
            fileInput.value = '';
            return;
        }

        fileNameSpan.textContent = file.name;
        const sizeInKb = (file.size / 1024).toFixed(1);
        fileSizeSpan.textContent = sizeInKb > 1024 
            ? `${(sizeInKb / 1024).toFixed(2)} MB` 
            : `${sizeInKb} KB`;

        promptDisplay.classList.add('d-none');
        selectedDisplay.classList.remove('d-none');
    }

    // Handle Form Submit Loading State
    if (uploadForm && submitBtn) {
        uploadForm.addEventListener('submit', () => {
            submitBtn.disabled = true;
            if (submitSpinner) {
                submitSpinner.classList.remove('d-none');
            }
            const btnText = submitBtn.querySelector('.btn-text');
            if (btnText) {
                btnText.innerHTML = '<i class="fa-solid fa-spinner fa-spin me-2"></i> Analyzing Resume with AI...';
            }
        });
    }
});
