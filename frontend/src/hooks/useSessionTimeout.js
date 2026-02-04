// frontend/src/hooks/useSessionTimeout.js
import { useEffect, useRef } from 'react';
import { useAuth } from '../context/AuthContext';

const useSessionTimeout = (timeoutMinutes = 30) => {
  const { logout } = useAuth();
  const timeoutRef = useRef(null);

  useEffect(() => {
    const resetTimer = () => {
      if (timeoutRef.current) {
        clearTimeout(timeoutRef.current);
      }
      
      timeoutRef.current = setTimeout(() => {
        alert('Your session has expired. You will be logged out.');
        logout();
      }, timeoutMinutes * 60 * 1000); // Convert minutes to milliseconds
    };

    // Set up event listeners to reset the timer
    const events = ['mousedown', 'mousemove', 'keypress', 'scroll', 'touchstart', 'click', 'keydown'];
    events.forEach(event => {
      document.addEventListener(event, resetTimer, true);
    });

    // Initialize the timer
    resetTimer();

    // Cleanup function
    return () => {
      if (timeoutRef.current) {
        clearTimeout(timeoutRef.current);
      }
      events.forEach(event => {
        document.removeEventListener(event, resetTimer, true);
      });
    };
  }, [logout, timeoutMinutes]);
};

export default useSessionTimeout;