// Hooks for the student DOT chat page.

const NEAR_BOTTOM_PX = 120;

type ScrollHook = {
  el: HTMLElement;
  stickToBottom: boolean;
};

// Keeps the message list scrolled to the newest message, but only while the
// student is already near the bottom so reading older messages is not interrupted.
export const DotChatScroll = {
  mounted(this: ScrollHook) {
    this.stickToBottom = true;
    this.el.scrollTop = this.el.scrollHeight;
  },
  beforeUpdate(this: ScrollHook) {
    const { scrollTop, clientHeight, scrollHeight } = this.el;
    this.stickToBottom = scrollHeight - (scrollTop + clientHeight) < NEAR_BOTTOM_PX;
  },
  updated(this: ScrollHook) {
    if (this.stickToBottom) {
      this.el.scrollTop = this.el.scrollHeight;
    }
  },
};

type ComposerHook = {
  el: HTMLTextAreaElement;
  resize: () => void;
  onSubmit: () => void;
  isStreaming: () => boolean;
};

// Message box: Enter sends, Shift+Enter inserts a newline, the box grows with its
// text and is cleared right after the form is submitted.
export const DotComposer = {
  mounted(this: ComposerHook) {
    this.isStreaming = () => this.el.dataset.streaming === 'true';

    this.resize = () => {
      this.el.style.height = 'auto';
      this.el.style.height = `${this.el.scrollHeight}px`;
    };

    this.el.addEventListener('input', this.resize);

    this.el.addEventListener('keydown', (event: KeyboardEvent) => {
      if (event.key === 'Enter' && !event.shiftKey && !event.isComposing) {
        event.preventDefault();
        // While DOT is still replying the server ignores new messages, so keep the draft.
        if (!this.isStreaming()) {
          this.el.form?.requestSubmit();
        }
      }
    });

    // Clear after LiveView has read the form values for this submit.
    this.onSubmit = () => {
      if (this.isStreaming()) return;
      setTimeout(() => {
        this.el.value = '';
        this.resize();
      }, 0);
    };
    this.el.form?.addEventListener('submit', this.onSubmit);
  },
  destroyed(this: ComposerHook) {
    this.el.form?.removeEventListener('submit', this.onSubmit);
  },
};
