import { createRoot } from "react-dom/client";
import App from "./App";
import "./index.css";

// react-leaflet 5 keeps its Leaflet instance in a ref across StrictMode's
// development double-mount, leaving an already-removed map. Rendering the app
// once keeps the map working in `npm run dev` without affecting production.
createRoot(document.getElementById("root")!).render(<App />);
