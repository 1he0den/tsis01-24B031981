import { useEffect } from 'react';

export function useScrollReveal() {
  useEffect(() => {
    const blocks = Array.from(document.querySelectorAll<HTMLElement>(
      'main section > :not(.cards), .cards > div'
    ));
    const preference = matchMedia('(prefers-reduced-motion: reduce)');
    const animations = new Map<HTMLElement, Animation>();
    let destination: HTMLElement | null = null;
    let timer = 0;

    function reveal(block: HTMLElement, delay = 0) {
      if (preference.matches) return;
      animations.get(block)?.cancel();
      const animation = block.animate([
        { opacity: 0, translate: '0 18px' },
        { opacity: 1, translate: '0 0' }
      ], { duration: 1400, delay, easing: 'ease-in-out', fill: 'backwards' });
      animations.set(block, animation);
      animation.onfinish = () => animations.delete(block);
    }

    const observer = new IntersectionObserver(entries => {
      for (const entry of entries) {
        if (entry.isIntersecting && !destination?.contains(entry.target)) {
          reveal(entry.target as HTMLElement);
        }
      }
    }, { threshold: 0.1 });
    blocks.forEach(block => observer.observe(block));

    function afterScroll() {
      if (!destination) return;
      window.clearTimeout(timer);
      timer = window.setTimeout(() => {
        blocks.filter(block => destination?.contains(block)).forEach((block, index) => {
          const bounds = block.getBoundingClientRect();
          if (bounds.bottom > 0 && bounds.top < innerHeight) reveal(block, index * 80);
        });
        destination = null;
      }, 100);
    }

    function onClick(event: MouseEvent) {
      if (event.ctrlKey || event.metaKey || event.altKey || event.shiftKey) return;
      const anchor = event.target instanceof Element && event.target.closest<HTMLAnchorElement>('a[href^="#"]');
      if (!anchor) return;
      destination = document.getElementById(anchor.hash.slice(1));
      afterScroll();
    }
    function onPreferenceChange() {
      if (preference.matches) animations.forEach(animation => animation.cancel());
    }
    preference.addEventListener('change', onPreferenceChange);
    document.addEventListener('click', onClick, true);
    window.addEventListener('scroll', afterScroll, { passive: true });
    return () => {
      observer.disconnect();
      window.clearTimeout(timer);
      animations.forEach(animation => animation.cancel());
      preference.removeEventListener('change', onPreferenceChange);
      document.removeEventListener('click', onClick, true);
      window.removeEventListener('scroll', afterScroll);
    };
  }, []);
}
