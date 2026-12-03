import { Link } from "react-router-dom";

export function NotFoundPage() {
  return (
    <div className="wrap py-20">
      <p className="eyebrow mb-3">404</p>
      <h1 className="text-[34px] leading-tight">This route is not on the map.</h1>
      <p className="mt-3 max-w-md text-[15px] text-ink-soft">
        The page you asked for does not exist. The public risk map is the place to
        start.
      </p>
      <Link to="/" className="btn btn-primary mt-6">
        Back to the risk map
      </Link>
    </div>
  );
}
